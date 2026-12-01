import { compileRenderPlan } from "../engine-neutral/render-plan.js";

function requireFunction(value, name) {
  if (typeof value !== "function") throw new TypeError(`PlayCanvas adapter requires ${name}.`);
}
function assetResource(resolved) {
  return resolved?.resource ?? resolved;
}
function instantiate(resolved, id) {
  const resource = assetResource(resolved);
  if (typeof resource?.instantiateRenderEntity === "function") return resource.instantiateRenderEntity({ castShadows: true });
  if (resolved?.entity) return resolved.entity;
  throw new Error(`Resolved GLB asset "${id}" has no renderable container resource.`);
}
function applyTransform(entity, transform, pc) {
  const position = transform.position ?? [0, 0, 0];
  const scale = transform.scale ?? [1, 1, 1];
  entity.setPosition?.(position[0], position[1], position[2]);
  entity.setLocalScale?.(scale[0], scale[1], scale[2]);
  if (transform.rotationQuaternion) {
    if (typeof pc.Quat !== "function" || typeof entity.setLocalRotation !== "function") {
      throw new Error("PlayCanvas runtime cannot apply quaternion transforms.");
    }
    entity.setLocalRotation(new pc.Quat(...transform.rotationQuaternion));
  }
}
function applyAnimation(entity, resolved, character, event, timeUs) {
  const resource = assetResource(resolved);
  const animations = resource?.animations ?? [];
  const match = animations.find((item) => (item.resource?.name ?? item.name) === event.clip);
  if (!match) throw new Error(`GLB for character "${character.id}" does not contain declared clip "${event.clip}".`);
  if (!entity.anim) {
    entity.addComponent("anim", { activate: false });
  }
  if (!entity.anim || typeof entity.anim.assignAnimation !== "function") {
    throw new Error("PlayCanvas AnimComponentSystem is not registered on the host application.");
  }
  if (!entity.__jedlClips?.has(event.clip)) {
    entity.anim.assignAnimation(event.clip, match.resource ?? match, undefined, 1, event.loop !== false);
    entity.__jedlClips ??= new Set();
    entity.__jedlClips.add(event.clip);
  }
  const layer = entity.anim.baseLayer;
  if (!layer) throw new Error("PlayCanvas could not create an animation base layer for the GLB clip.");
  if (layer.activeState !== event.clip) layer.play(event.clip);
  layer.pause();
  layer.activeStateCurrentTime = Math.max(0, (timeUs - event.atUs) / 1_000_000);
  entity.anim.speed = 0;
}

export function createPlayCanvasAdapter({ pc, app, resolveAsset, applyStyle }) {
  if (!pc || !app?.root) throw new TypeError("A PlayCanvas runtime module and initialized host AppBase are required.");
  requireFunction(pc.Entity, "Entity");
  requireFunction(resolveAsset, "an offline asset resolver");
  requireFunction(app.root.addChild, "app.root.addChild");
  requireFunction(app.root.removeChild, "app.root.removeChild");
  requireFunction(applyStyle, "a StylePackage material binder");
  let session = null;

  async function mount(input) {
    if (session) throw new Error("PlayCanvas adapter already has a mounted scene.");
    const plan = compileRenderPlan({ ...input, renderer: "3d" });
    const root = new pc.Entity(`jedl:${plan.sceneId}`);
    const entityById = new Map();
    const resolvedByEntity = new Map();
    try {
      if (plan.scene.environmentAssetId) {
        const environmentAsset = input.storyScript.assets.find((asset) => asset.id === plan.scene.environmentAssetId);
        const resolved = await resolveAsset(environmentAsset, { pc, app, purpose: "environment" });
        const environment = instantiate(resolved, environmentAsset.id);
        environment.name = `environment:${environmentAsset.id}`;
        root.addChild(environment);
      }
      for (const item of plan.entities) {
        const resolved = await resolveAsset(item.asset, { pc, app, purpose: item.kind });
        const entity = instantiate(resolved, item.asset.id);
        entity.name = item.id;
        applyTransform(entity, item.transform, pc);
        root.addChild(entity);
        entityById.set(item.id, entity);
        resolvedByEntity.set(item.id, resolved);
      }
      const cameraEntity = new pc.Entity(`camera:${plan.cameraShot.cameraId}`);
      cameraEntity.addComponent("camera", {
        projection: plan.cameraShot.lens.projection === "orthographic" ? pc.PROJECTION_ORTHOGRAPHIC : pc.PROJECTION_PERSPECTIVE,
        fov: 2 * Math.atan((plan.cameraShot.lens.sensorWidthMm ?? 36) / (2 * plan.cameraShot.lens.focalLengthMm)) * 180 / Math.PI,
        nearClip: 0.1,
        farClip: 1000,
      });
      root.addChild(cameraEntity);
      app.root.addChild(root);
      await applyStyle({ pc, app, root, stylePackage: plan.stylePackage, anchors: plan.visualBible.anchors });
      session = { root, cameraEntity, entityById, resolvedByEntity, input };
      await renderAt(plan.timeUs);
      return Object.freeze({ adapter: "playcanvas-3d", sceneId: plan.sceneId, renderAt, dispose });
    } catch (error) {
      app.root.removeChild(root);
      root.destroy?.();
      throw error;
    }
  }

  async function renderAt(timeUs) {
    if (!session) throw new Error("PlayCanvas scene is not mounted.");
    const plan = compileRenderPlan({ ...session.input, timeUs, renderer: "3d" });
    const camera = session.cameraEntity;
    camera.setPosition?.(...plan.camera.position);
    camera.lookAt?.(...plan.camera.lookAt);
    const sensorWidth = plan.cameraShot.lens.sensorWidthMm ?? 36;
    camera.camera.fov = 2 * Math.atan(sensorWidth / (2 * plan.camera.focalLengthMm)) * 180 / Math.PI;
    for (const event of plan.activeTransforms) {
      const character = plan.entities.find((entity) => entity.kind === "character" && entity.refId === event.targetId);
      const entity = character && session.entityById.get(character.id);
      if (entity) entity.setPosition?.(...event.position);
    }
    for (const event of plan.activeAnimations) {
      const character = plan.entities.find((entity) => entity.kind === "character" && entity.refId === event.targetId);
      const entity = character && session.entityById.get(character.id);
      if (!entity) throw new Error(`Animation target "${event.targetId}" is not present in the mounted scene.`);
      applyAnimation(entity, session.resolvedByEntity.get(character.id), character.character, event, timeUs);
    }
    app.render?.();
    return plan;
  }

  function dispose() {
    if (!session) return;
    app.root.removeChild(session.root);
    session.root.destroy?.();
    session = null;
  }

  return Object.freeze({ id: "playcanvas-3d", mount, renderAt, dispose, get mounted() { return session !== null; } });
}
