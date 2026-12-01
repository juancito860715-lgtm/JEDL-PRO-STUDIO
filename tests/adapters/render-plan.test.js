import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { compileRenderPlan, evaluateCameraKeyframes } from "../../src/adapters/engine-neutral/render-plan.js";

const load = (path) => JSON.parse(readFileSync(new URL(path, import.meta.url), "utf8"));
const story = load("../../contracts/storyscript/0.1.0/example-project.json");
const bible = load("../../contracts/visual-consistency/0.1.0/example-project.json");
const style = load("../../contracts/style-package/0.1.0/example-style-package.json");
const camera = load("../../contracts/camera-track/0.1.0/example-camera-track.json");
const input = (overrides = {}) => ({ storyScript: story, visualBible: bible, stylePackages: style, cameraTrack: camera, sceneId: "river-meeting", timeUs: 3_000_000, ...overrides });
const throwsDiagnostic = (fn, pattern) => assert.throws(fn, (error) => pattern.test(error.diagnostics?.[0]?.message ?? error.message));

test("render plan binds StoryScript, StylePackage, CameraTrack and Visual Bible", () => {
  const plan = compileRenderPlan(input({ renderer: "3d" }));
  assert.equal(plan.projectId, story.project.id);
  assert.equal(plan.cameraShot.visualBibleShotId, "shot-river-wide");
  assert.equal(plan.stylePackage.visualBibleAnchorId, "style-master");
  assert.deepEqual(plan.visualBible.anchors.map((anchor) => anchor.id).sort(), ["ochun-identity", "river-environment", "shango-identity", "style-master"].sort());
  assert.equal(plan.entities.length, 2);
  assert.equal(plan.activeAnimations[0].clip, "gesture");
  assert.equal(plan.audioCues.length, 1);
  assert.ok(plan.warnings.some((warning) => warning.code === "ASSET_RIGHTS_UNVERIFIED"));
});

test("2D adapter refuses 3D model assets instead of silently substituting", () => {
  throwsDiagnostic(() => compileRenderPlan(input({ renderer: "2d" })), /asset kind "model3d"/);
});

test("project, camera and visual bible references must remain aligned", () => {
  const changedBible = structuredClone(bible);
  changedBible.storyProjectId = "another-project";
  throwsDiagnostic(() => compileRenderPlan(input({ visualBible: changedBible, renderer: "3d" })), /same project/);
});

test("locked visual overrides require approval before renderer access", () => {
  const changedBible = structuredClone(bible);
  changedBible.shots[0].overrides.push({ anchorId: "ochun-identity", field: "wardrobe", reason: "unapproved change", approval: "pending" });
  throwsDiagnostic(() => compileRenderPlan(input({ visualBible: changedBible, renderer: "3d" })), /not approved/);
});

test("camera keyframes interpolate from absolute scene time", () => {
  const shot = camera.shots[0];
  const frame = evaluateCameraKeyframes(shot, 2_000_000);
  assert.deepEqual(frame.position, [0, 2.225, 7.5]);
  const repeated = evaluateCameraKeyframes(shot, 2_000_000);
  assert.deepEqual(repeated.position, frame.position);
});
