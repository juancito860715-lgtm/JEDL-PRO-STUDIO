import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createPlayCanvasAdapter } from "../../src/adapters/playcanvas/index.js";
import { createPixiAdapter } from "../../src/adapters/pixijs/index.js";

const load = (path) => JSON.parse(readFileSync(new URL(path, import.meta.url), "utf8"));
const story = load("../../contracts/storyscript/0.1.0/example-project.json");
const bible = load("../../contracts/visual-consistency/0.1.0/example-project.json");
const style = load("../../contracts/style-package/0.1.0/example-style-package.json");
const camera = load("../../contracts/camera-track/0.1.0/example-camera-track.json");
const input = { storyScript: story, visualBible: bible, stylePackages: style, cameraTrack: camera, sceneId: "river-meeting", timeUs: 3_000_000 };

class FakeEntity {
  constructor(name = "") { this.name = name; this.children = []; this.destroyed = false; }
  addChild(child) { this.children.push(child); child.parent = this; }
  removeChild(child) { this.children = this.children.filter((item) => item !== child); }
  setPosition(...value) { this.position = value; }
  setLocalScale(...value) { this.scale = value; }
  setLocalRotation(value) { this.rotation = value; }
  lookAt(...value) { this.lookTarget = value; }
  addComponent(type, options = {}) {
    if (type === "camera") this.camera = { ...options };
    if (type === "anim") {
      const layer = { activeState: null, activeStateCurrentTime: 0, play(name) { this.activeState = name; }, pause() {} };
      this.anim = { baseLayer: layer, assigned: [], assignAnimation(name, track) { this.assigned.push({ name, track }); if (!layer.activeState) layer.activeState = name; } };
    }
  }
  destroy() { this.destroyed = true; }
}
class FakeQuat { constructor(...values) { this.values = values; } }

test("PlayCanvas adapter mounts a real-asset scene and seeks named GLB clips by absolute time", async () => {
  const app = { root: new FakeEntity("app-root"), renderCount: 0, render() { this.renderCount += 1; } };
  const pc = { Entity: FakeEntity, Quat: FakeQuat, PROJECTION_PERSPECTIVE: 0, PROJECTION_ORTHOGRAPHIC: 1 };
  const resolveAsset = async (asset) => ({
    resource: {
      animations: ["idle", "walk", "gesture"].map((name) => ({ resource: { name, duration: 2 } })),
      instantiateRenderEntity: () => new FakeEntity(asset.id),
    },
  });
  let stylesApplied = 0;
  const adapter = createPlayCanvasAdapter({ pc, app, resolveAsset, applyStyle: async () => { stylesApplied += 1; } });
  await adapter.mount(input);
  const sceneRoot = app.root.children[0];
  const ochun = sceneRoot.children.find((entity) => entity.name === "ochun-entity");
  assert.equal(stylesApplied, 1);
  assert.equal(ochun.anim.baseLayer.activeState, "gesture");
  await adapter.renderAt(3_500_000);
  assert.equal(ochun.anim.baseLayer.activeStateCurrentTime, 1);
  assert.ok(app.renderCount >= 2);
  adapter.dispose();
  assert.equal(sceneRoot.destroyed, true);
  assert.equal(adapter.mounted, false);
});

test("PixiJS adapter maps image layers and deterministic sprite frames without a 3D runtime", async () => {
  const imageStory = structuredClone(story);
  for (const asset of imageStory.assets) {
    if (["char-ochun-glb", "char-shango-glb", "river-environment"].includes(asset.id)) asset.kind = "image";
  }
  const calls = { initialized: 0, rendered: 0, destroyed: 0, styled: 0 };
  class FakeContainer { constructor() { this.children = []; } addChild(child) { this.children.push(child); } }
  class FakeSprite {
    constructor(texture) { this.texture = texture; this.anchor = { set() {} }; this.scale = { set() {} }; }
  }
  class FakeAnimatedSprite extends FakeSprite {
    constructor(textures) { super({}); this.textures = textures; }
    gotoAndStop(frame) { this.currentFrame = frame; }
  }
  class FakeApplication {
    constructor() {
      this.stage = new FakeContainer();
      this.canvas = {};
      this.renderer = { render: () => { calls.rendered += 1; } };
    }
    async init(options) { this.options = options; calls.initialized += 1; }
    destroy() { calls.destroyed += 1; }
  }
  const PIXI = { Application: FakeApplication, Sprite: FakeSprite, AnimatedSprite: FakeAnimatedSprite };
  const adapter = createPixiAdapter({
    PIXI,
    container: { appendChild() {} },
    resolveAsset: async () => ({ texture: { source: {} }, animations: { gesture: [{}, {}] }, animationFrameRate: 12 }),
    applyStyle: async () => { calls.styled += 1; },
  });
  const mounted = await adapter.mount({ ...input, storyScript: imageStory });
  assert.equal(calls.initialized, 1);
  assert.equal(calls.styled, 1);
  await adapter.renderAt(3_500_000);
  const ochun = mounted.app.stage.children.find((sprite) => sprite.name === "ochun-entity");
  assert.equal(ochun.currentFrame, 1);
  assert.ok(calls.rendered >= 2);
  adapter.dispose();
  assert.equal(calls.destroyed, 1);
  assert.equal(adapter.mounted, false);
});
