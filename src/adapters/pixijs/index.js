import { compileRenderPlan } from "../engine-neutral/render-plan.js";

function getTexture(resource) {
  if (resource?.texture) return resource.texture;
  if (resource?.baseTexture || resource?.source) return resource;
  return null;
}

export function createPixiAdapter({ PIXI, resolveAsset, applyStyle, container, width = 1280, height = 720, backgroundColor = 0x101018 }) {
  if (!PIXI?.Application || !PIXI?.Sprite || typeof resolveAsset !== "function" || typeof applyStyle !== "function") {
    throw new TypeError("PixiJS v8 Application, Sprite, offline asset resolver and StylePackage binder are required.");
  }
  let session = null;

  async function mount(input) {
    if (session) throw new Error("PixiJS adapter already has a mounted scene.");
    const plan = compileRenderPlan({ ...input, renderer: "2d" });
    const app = new PIXI.Application();
    await app.init({ width, height, backgroundColor, preference: "webgl", autoStart: false, sharedTicker: false });
    app.stage.sortableChildren = true;
    const sprites = new Map();
    const resources = new Map();
    try {
      await applyStyle({ PIXI, app, stage: app.stage, stylePackage: plan.stylePackage, anchors: plan.visualBible.anchors });
      if (container?.appendChild) container.appendChild(app.canvas);
      for (const item of plan.entities) {
        const resolved = await resolveAsset(item.asset, { PIXI, purpose: item.kind });
        const resource = resolved?.resource ?? resolved;
        const texture = getTexture(resource);
        if (!texture) throw new Error(`PixiJS resolver did not return a texture for asset "${item.asset.id}".`);
        const firstActive = plan.activeAnimations.find((event) => event.targetId === item.refId);
        const availableFrames = firstActive ? resource?.animations?.[firstActive.clip] : Object.values(resource?.animations ?? {}).find(Array.isArray);
        const sprite = Array.isArray(availableFrames) && typeof PIXI.AnimatedSprite === "function"
          ? new PIXI.AnimatedSprite(availableFrames)
          : new PIXI.Sprite(texture);
        sprite.name = item.id;
        sprite.anchor?.set?.(0.5);
        sprite.zIndex = item.layer + (item.transform.position?.[2] ?? 0);
        const scale = item.transform.scale ?? [1, 1, 1];
        sprite.scale?.set?.(scale[0], scale[1]);
        sprite.rotation = 0;
        app.stage.addChild(sprite);
        sprites.set(item.id, sprite);
        resources.set(item.id, resource);
      }
      session = { app, sprites, resources, input, plan };
      await renderAt(plan.timeUs);
      return Object.freeze({ adapter: "pixijs-2d", sceneId: plan.sceneId, app, renderAt, dispose });
    } catch (error) {
      app.destroy?.({ removeView: true }, { children: true, texture: false, textureSource: false });
      session = null;
      throw error;
    }
  }

  async function renderAt(timeUs) {
    if (!session) throw new Error("PixiJS scene is not mounted.");
    const plan = compileRenderPlan({ ...session.input, timeUs, renderer: "2d" });
    const cameraX = plan.camera.position[0];
    const cameraY = plan.camera.position[1];
    const transformByTarget = new Map(plan.activeTransforms.map((event) => [event.targetId, event]));
    for (const item of plan.entities) {
      const sprite = session.sprites.get(item.id);
      const resource = session.resources.get(item.id);
      const position = transformByTarget.get(item.refId)?.position ?? item.transform.position ?? [0, 0, 0];
      const parallax = Number.isFinite(item.asset.metadata?.parallax) ? Math.max(0, Math.min(2, item.asset.metadata.parallax)) : 1;
      sprite.x = position[0] - cameraX * parallax;
      sprite.y = position[1] - cameraY * parallax;
      sprite.zIndex = item.layer + position[2];
      const quaternion = item.transform.rotationQuaternion;
      sprite.rotation = item.transform.rotationRadians ?? (quaternion ? 2 * Math.atan2(quaternion[2], quaternion[3]) : 0);
      const animation = plan.activeAnimations.find((event) => event.targetId === item.refId);
      if (animation) {
        const frames = resource?.animations?.[animation.clip];
        if (!Array.isArray(frames) || frames.length === 0 || typeof sprite.gotoAndStop !== "function") {
          throw new Error(`2D asset "${item.asset.id}" has no sprite-sheet clip "${animation.clip}".`);
        }
        const fps = Number.isFinite(resource.animationFrameRate) ? resource.animationFrameRate : 24;
        const frameIndex = Math.min(frames.length - 1, Math.floor(Math.max(0, timeUs - animation.atUs) * fps / 1_000_000));
        sprite.textures = frames;
        sprite.gotoAndStop(frameIndex);
      }
    }
    session.app.renderer.render({ container: session.app.stage });
    session.plan = plan;
    return plan;
  }

  function dispose() {
    if (!session) return;
    session.app.destroy?.({ removeView: true }, { children: true, texture: false, textureSource: false });
    session = null;
  }

  return Object.freeze({ id: "pixijs-2d", mount, renderAt, dispose, get mounted() { return session !== null; } });
}
