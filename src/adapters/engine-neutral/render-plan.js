import { CoreValidationError, diagnostic } from "../../core/diagnostics.js";
import { parseStoryScript } from "../../core/storyscript/parser.js";

const isRecord = (value) => value !== null && typeof value === "object" && !Array.isArray(value);
const activeAt = (event, timeUs) => event.atUs <= timeUs && timeUs < event.atUs + (event.durationUs ?? 0);
const fail = (code, message, path = "$") => {
  throw new CoreValidationError("Render plan compilation failed.", [diagnostic(code, message, path)]);
};
const clone = (value) => JSON.parse(JSON.stringify(value));

function ease(t, name) {
  switch (name) {
    case "ease-in": return t * t;
    case "ease-out": return 1 - (1 - t) * (1 - t);
    case "ease-in-out": return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
    case "smoothstep": return t * t * (3 - 2 * t);
    default: return t;
  }
}
const lerp = (a, b, t) => a + (b - a) * t;
const lerpVector = (a, b, t) => a.map((value, index) => lerp(value, b[index], t));

export function evaluateCameraKeyframes(shot, timeUs) {
  const frames = shot.keyframes;
  if (!Number.isSafeInteger(timeUs) || timeUs < shot.startUs || timeUs > shot.startUs + shot.durationUs) {
    throw new RangeError("Camera evaluation time is outside the shot.");
  }
  let left = frames[0];
  let right = frames[frames.length - 1];
  for (let index = 0; index < frames.length - 1; index += 1) {
    if (timeUs >= frames[index].atUs && timeUs <= frames[index + 1].atUs) {
      left = frames[index];
      right = frames[index + 1];
      break;
    }
  }
  const span = right.atUs - left.atUs;
  const raw = span === 0 ? 0 : (timeUs - left.atUs) / span;
  const t = ease(Math.max(0, Math.min(1, raw)), left.easing);
  return Object.freeze({
    position: Object.freeze(lerpVector(left.position, right.position, t)),
    lookAt: Object.freeze(lerpVector(left.lookAt, right.lookAt, t)),
    focalLengthMm: lerp(left.focalLengthMm ?? shot.lens.focalLengthMm, right.focalLengthMm ?? shot.lens.focalLengthMm, t),
    focusDistanceMeters: lerp(left.focusDistanceMeters ?? 1, right.focusDistanceMeters ?? 1, t),
    apertureFNumber: lerp(left.apertureFNumber ?? 5.6, right.apertureFNumber ?? 5.6, t),
    rollDegrees: lerp(left.rollDegrees ?? 0, right.rollDegrees ?? 0, t),
  });
}

function selectStylePackage(stylePackages, projectId, shotId) {
  const packages = Array.isArray(stylePackages) ? stylePackages : [stylePackages];
  const valid = packages.filter(Boolean).filter((item) => item.storyProjectId === projectId);
  const specific = valid.find((item) => item.scope?.kind === "shot" && item.scope.targetRef === shotId);
  const project = valid.find((item) => item.scope?.kind === "project" && item.scope.targetRef === projectId);
  const selected = specific ?? project;
  if (!selected) fail("STYLE_PACKAGE_MISSING", "No StylePackage matches this project or shot.", "$.stylePackages");
  return selected;
}

export function compileRenderPlan({ storyScript, visualBible, stylePackages, cameraTrack, sceneId, timeUs, renderer }) {
  if (!isRecord(visualBible) || !isRecord(cameraTrack)) fail("RENDER_CONTRACTS_REQUIRED", "Visual Bible and CameraTrack are required.");
  if (!["3d", "2d"].includes(renderer)) fail("RENDERER_KIND_INVALID", "renderer must be 3d or 2d.", "$.renderer");
  if (!Number.isSafeInteger(timeUs) || timeUs < 0) fail("TIME_INVALID", "timeUs must be a non-negative integer.", "$.timeUs");

  const story = parseStoryScript(storyScript);
  const projectId = story.project.id;
  if (visualBible.storyProjectId !== projectId || cameraTrack.projectId !== projectId) {
    fail("PROJECT_REFERENCE_MISMATCH", "StoryScript, Visual Bible and CameraTrack must reference the same project.");
  }
  if (cameraTrack.timebase?.unit !== "microseconds" || cameraTrack.evaluation?.mode !== "absolute-time") {
    fail("CAMERA_TIMEBASE_UNSUPPORTED", "CameraTrack must use absolute scene-local microseconds.");
  }

  const scene = story.scenes.find((item) => item.id === sceneId);
  if (!scene) fail("SCENE_NOT_FOUND", `Scene "${sceneId}" does not exist.`, "$.sceneId");
  if (timeUs >= scene.durationUs) fail("TIME_OUT_OF_SCENE", "timeUs must be inside the scene duration.", "$.timeUs");

  const bibleShot = visualBible.shots.find((shot) => shot.sceneId === sceneId && timeUs >= shot.startUs && timeUs < shot.startUs + shot.durationUs);
  if (!bibleShot) fail("VISUAL_BIBLE_SHOT_MISSING", "No Visual Bible shot covers this scene time.");
  const cameraShot = cameraTrack.shots.find((shot) => shot.visualBibleShotId === bibleShot.id);
  if (!cameraShot || cameraShot.sceneId !== sceneId || cameraShot.startUs !== bibleShot.startUs || cameraShot.durationUs !== bibleShot.durationUs) {
    fail("CAMERA_BIBLE_SHOT_MISMATCH", "CameraTrack shot must match the selected Visual Bible shot by scene and timing.");
  }
  const cameraEvent = scene.events.find((event) => event.id === cameraShot.storyEventId);
  if (!cameraEvent || cameraEvent.type !== "camera.shot" || cameraEvent.cameraId !== cameraShot.cameraId ||
      cameraEvent.atUs !== cameraShot.startUs || cameraEvent.durationUs !== cameraShot.durationUs ||
      cameraEvent.shotSize !== cameraShot.shotSize || cameraEvent.movement !== cameraShot.movement.type ||
      cameraEvent.lensMm !== cameraShot.lens.focalLengthMm) {
    fail("CAMERA_STORY_EVENT_MISMATCH", "CameraTrack shot does not match its StoryScript camera.shot event.");
  }

  const stylePackage = selectStylePackage(stylePackages, projectId, bibleShot.id);
  if (stylePackage.visualBibleAnchorId === undefined || stylePackage.schemaVersion !== "0.1.0") {
    fail("STYLE_PACKAGE_INVALID", "StylePackage 0.1.0 with a Visual Bible style anchor is required.");
  }
  const anchors = new Map(visualBible.anchors.map((anchor) => [anchor.id, anchor]));
  const assets = new Map(story.assets.map((asset) => [asset.id, asset]));
  const characters = new Map(story.characters.map((character) => [character.id, character]));
  const styleAnchor = anchors.get(stylePackage.visualBibleAnchorId);
  if (!styleAnchor || styleAnchor.type !== "style") fail("STYLE_ANCHOR_INVALID", "StylePackage must reference a Visual Bible style anchor.");
  const requiredAnchorIds = new Set([...visualBible.visualRules.globalAnchorIds, ...bibleShot.anchorIds]);
  if (!requiredAnchorIds.has(styleAnchor.id)) fail("STYLE_ANCHOR_NOT_INHERITED", "Selected shot must inherit the StylePackage anchor.");

  const resolvedAnchors = [];
  for (const anchorId of requiredAnchorIds) {
    const anchor = anchors.get(anchorId);
    if (!anchor) fail("VISUAL_ANCHOR_MISSING", `Visual Bible anchor "${anchorId}" is missing.`);
    if (anchor.requiresRenderableAsset && anchor.realization === "reference-only") {
      fail("RENDERABLE_ASSET_REQUIRED", `Anchor "${anchor.id}" is reference-only and cannot be rendered as an asset.`);
    }
    if (anchor.assetRef) {
      const asset = assets.get(anchor.assetRef);
      if (!asset) fail("ANCHOR_ASSET_MISSING", `Anchor "${anchor.id}" references missing asset "${anchor.assetRef}".`);
      if (asset.rights?.status === "restricted") fail("ASSET_RIGHTS_RESTRICTED", `Asset "${asset.id}" has restricted rights.`);
    }
    resolvedAnchors.push(clone(anchor));
  }

  for (const subjectId of bibleShot.subjectRefs) {
    if (!characters.has(subjectId)) fail("BIBLE_CHARACTER_MISSING", `Visual Bible shot references missing character "${subjectId}".`);
    const identity = resolvedAnchors.find((anchor) => anchor.type === "character" && anchor.subjectRef === subjectId);
    if (!identity) fail("CHARACTER_IDENTITY_ANCHOR_MISSING", `Character "${subjectId}" has no inherited identity anchor.`);
  }
  if (scene.environmentAssetId && !resolvedAnchors.some((anchor) => anchor.type === "environment" && anchor.subjectRef === scene.environmentAssetId)) {
    fail("ENVIRONMENT_ANCHOR_MISSING", "The scene environment has no inherited Visual Bible anchor.");
  }
  for (const override of bibleShot.overrides) {
    const anchor = anchors.get(override.anchorId);
    if (!anchor) fail("OVERRIDE_ANCHOR_MISSING", `Override references missing anchor "${override.anchorId}".`);
    if ((anchor.lock === "locked" || !visualBible.visualRules.allowUnapprovedOverrides) && override.approval !== "approved") {
      fail("VISUAL_OVERRIDE_NOT_APPROVED", `Override for locked anchor "${anchor.id}" is not approved.`);
    }
  }

  const allowedKinds = renderer === "3d" ? new Set(["model3d", "scene3d", "image", "texture"]) : new Set(["image", "texture", "video"]);
  const entities = scene.entities.map((entity) => {
    const character = entity.kind === "character" ? characters.get(entity.refId) : null;
    const assetId = character ? character.assetId : entity.refId;
    const asset = assets.get(assetId);
    if (!asset) fail("ENTITY_ASSET_MISSING", `Entity "${entity.id}" has no asset record.`);
    if (!allowedKinds.has(asset.kind)) fail("ASSET_KIND_UNSUPPORTED", `Renderer "${renderer}" cannot render asset kind "${asset.kind}" for entity "${entity.id}".`);
    if (asset.rights?.status === "restricted") fail("ASSET_RIGHTS_RESTRICTED", `Asset "${asset.id}" has restricted rights.`);
    if (character) {
      const identity = resolvedAnchors.find((anchor) => anchor.type === "character" && anchor.subjectRef === character.id);
      if (identity?.assetRef && identity.assetRef !== character.assetId) fail("CHARACTER_ASSET_ANCHOR_MISMATCH", `Character "${character.id}" asset differs from its locked identity anchor.`);
    }
    return Object.freeze({ id: entity.id, kind: entity.kind, refId: entity.refId, asset: clone(asset), transform: clone(entity.transform ?? {}), layer: entity.layer ?? 0, character: character ? clone(character) : null });
  });

  const activeAnimations = scene.events.filter((event) => event.type === "character.animation" && activeAt(event, timeUs)).map((event) => clone(event));
  const activeTransforms = [...scene.events].filter((event) => event.type === "character.transform" && event.atUs <= timeUs).sort((a, b) => a.atUs - b.atUs || a.id.localeCompare(b.id)).reduce((latest, event) => { latest.set(event.targetId, clone(event)); return latest; }, new Map());
  const audioCues = scene.events.filter((event) => event.type === "audio.cue" && activeAt(event, timeUs)).map((event) => clone(event));
  const subtitles = scene.events.filter((event) => event.type === "subtitle.cue" && activeAt(event, timeUs)).map((event) => clone(event));
  const camera = evaluateCameraKeyframes(cameraShot, timeUs);
  const warnings = story.assets.filter((asset) => asset.rights?.status === "unverified" && entities.some((entity) => entity.asset.id === asset.id)).map((asset) => ({
    code: "ASSET_RIGHTS_UNVERIFIED", assetId: asset.id, message: "Asset rights are unverified; production delivery requires rights review."
  }));

  return Object.freeze({
    schemaVersion: "0.1.0",
    projectId,
    sceneId,
    timeUs,
    renderer,
    timebase: Object.freeze({ unit: "microseconds", frameRate: clone(story.settings.timebase.frameRate), audioSampleRate: story.settings.timebase.audioSampleRate }),
    scene: Object.freeze({ id: scene.id, durationUs: scene.durationUs, environmentAssetId: scene.environmentAssetId ?? null }),
    entities: Object.freeze(entities),
    cameraShot: clone(cameraShot),
    camera,
    stylePackage: clone(stylePackage),
    visualBible: Object.freeze({ id: visualBible.id, sourceMode: visualBible.sourceMode, seed: visualBible.seed, anchors: Object.freeze(resolvedAnchors) }),
    activeAnimations: Object.freeze(activeAnimations),
    activeTransforms: Object.freeze([...activeTransforms.values()]),
    audioCues: Object.freeze(audioCues),
    subtitles: Object.freeze(subtitles),
    warnings: Object.freeze(warnings),
  });
}
