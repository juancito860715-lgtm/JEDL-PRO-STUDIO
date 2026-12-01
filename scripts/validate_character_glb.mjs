import fs from 'node:fs/promises';
import path from 'node:path';
import { createHash } from 'node:crypto';

const REQUIRED_CLIPS = {
  idle: 8.0,
  walk: 1.0,
  run: 0.71
};
const TOLERANCE_SECONDS = 0.025;
const REQUIRED_JOINTS = 53;

function assert(condition, message) {
  if (!condition) throw new Error(message);
}

function parseGlb(buffer, filename) {
  assert(buffer.length >= 20, filename + ': file is too small to be a GLB');
  assert(buffer.toString('ascii', 0, 4) === 'glTF', filename + ': GLB magic is missing');
  assert(buffer.readUInt32LE(4) === 2, filename + ': GLB version must be 2');
  assert(buffer.readUInt32LE(8) === buffer.length, filename + ': declared GLB length does not match file size');

  let offset = 12;
  let json = null;
  let bin = null;
  while (offset + 8 <= buffer.length) {
    const length = buffer.readUInt32LE(offset);
    const type = buffer.readUInt32LE(offset + 4);
    const start = offset + 8;
    const end = start + length;
    assert(end <= buffer.length, filename + ': GLB chunk exceeds file bounds');
    const chunk = buffer.subarray(start, end);
    if (type === 0x4e4f534a) json = JSON.parse(chunk.toString('utf8').replace(/\0+$/g, '').trim());
    if (type === 0x004e4942) bin = chunk;
    offset = end;
  }
  assert(json, filename + ': JSON chunk is missing');
  assert(bin, filename + ': BIN chunk is missing');
  return { json, bin };
}

function componentBytes(type) {
  return ({ 5121: 1, 5123: 2, 5125: 4, 5126: 4 })[type] || 0;
}

function readComponent(bin, offset, type, normalized) {
  if (type === 5121) return normalized ? bin.readUInt8(offset) / 255 : bin.readUInt8(offset);
  if (type === 5123) return normalized ? bin.readUInt16LE(offset) / 65535 : bin.readUInt16LE(offset);
  if (type === 5125) return normalized ? bin.readUInt32LE(offset) / 4294967295 : bin.readUInt32LE(offset);
  if (type === 5126) return bin.readFloatLE(offset);
  throw new Error('Unsupported glTF accessor component type: ' + type);
}

function accessorLayout(gltf, accessorIndex, filename) {
  const accessor = gltf.accessors?.[accessorIndex];
  assert(accessor, filename + ': missing accessor ' + accessorIndex);
  assert(accessor.bufferView !== undefined, filename + ': sparse-only accessor is not accepted for skin data');
  const view = gltf.bufferViews?.[accessor.bufferView];
  assert(view, filename + ': missing bufferView for accessor ' + accessorIndex);
  const bytes = componentBytes(accessor.componentType);
  assert(bytes > 0, filename + ': unsupported accessor component type');
  const components = ({ SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4, MAT4: 16 })[accessor.type];
  assert(components, filename + ': unsupported accessor shape ' + accessor.type);
  const elementBytes = bytes * components;
  return {
    accessor,
    view,
    start: (view.byteOffset || 0) + (accessor.byteOffset || 0),
    stride: view.byteStride || elementBytes,
    bytes,
    components
  };
}

function checkSkinWeights(gltf, bin, skin, filename) {
  let checkedVertices = 0;
  let worstDeviation = 0;
  let weightedPrimitives = 0;
  for (const mesh of gltf.meshes || []) {
    for (const primitive of mesh.primitives || []) {
      const attributes = primitive.attributes || {};
      if (attributes.JOINTS_0 === undefined || attributes.WEIGHTS_0 === undefined) continue;
      weightedPrimitives++;
      const jointLayout = accessorLayout(gltf, attributes.JOINTS_0, filename);
      const weightLayout = accessorLayout(gltf, attributes.WEIGHTS_0, filename);
      assert(jointLayout.accessor.type === 'VEC4', filename + ': JOINTS_0 must be VEC4');
      assert(weightLayout.accessor.type === 'VEC4', filename + ': WEIGHTS_0 must be VEC4');
      assert(jointLayout.accessor.count === weightLayout.accessor.count, filename + ': JOINTS_0/WEIGHTS_0 vertex count mismatch');

      for (let i = 0; i < weightLayout.accessor.count; i++) {
        let sum = 0;
        for (let k = 0; k < 4; k++) {
          const jointOffset = jointLayout.start + i * jointLayout.stride + k * jointLayout.bytes;
          const joint = readComponent(bin, jointOffset, jointLayout.accessor.componentType, false);
          assert(Number.isInteger(joint) && joint >= 0 && joint < skin.joints.length,
            filename + ': skin joint index is outside the skin joint table');
          const weightOffset = weightLayout.start + i * weightLayout.stride + k * weightLayout.bytes;
          const weight = readComponent(bin, weightOffset, weightLayout.accessor.componentType, !!weightLayout.accessor.normalized);
          assert(Number.isFinite(weight) && weight >= -0.001 && weight <= 1.001,
            filename + ': invalid skin weight');
          sum += weight;
        }
        const deviation = Math.abs(sum - 1);
        worstDeviation = Math.max(worstDeviation, deviation);
        assert(deviation <= 0.02, filename + ': skin weights do not normalize to 1 (deviation ' + deviation + ')');
        checkedVertices++;
      }
    }
  }
  assert(weightedPrimitives > 0 && checkedVertices > 0, filename + ': no skinned primitive with JOINTS_0/WEIGHTS_0 found');
  return { weightedPrimitives, checkedVertices, worstWeightSumDeviation: worstDeviation };
}

function clipDuration(gltf, animation, filename) {
  const ranges = [];
  for (const sampler of animation.samplers || []) {
    const accessor = gltf.accessors?.[sampler.input];
    assert(accessor, filename + ': animation ' + animation.name + ' has a missing input accessor');
    assert(Array.isArray(accessor.min) && Array.isArray(accessor.max), filename + ': animation input accessor lacks min/max');
    ranges.push(accessor.max[0] - accessor.min[0]);
  }
  assert(ranges.length > 0, filename + ': animation ' + animation.name + ' has no samplers');
  return Math.max(...ranges);
}

async function inspect(filePath) {
  const filename = path.basename(filePath);
  const buffer = await fs.readFile(filePath);
  const { json: gltf, bin } = parseGlb(buffer, filename);
  assert(buffer.length > 100_000, filename + ': file size is unexpectedly small');
  assert(Array.isArray(gltf.skins) && gltf.skins.length > 0, filename + ': no glTF skin found');

  const skin = gltf.skins[0];
  assert(Array.isArray(skin.joints) && skin.joints.length === REQUIRED_JOINTS,
    filename + ': expected ' + REQUIRED_JOINTS + ' joints, found ' + (skin.joints?.length || 0));
  for (const joint of skin.joints) {
    assert(Number.isInteger(joint) && joint >= 0 && joint < gltf.nodes.length, filename + ': skin references an invalid node');
  }
  const inverseAccessor = gltf.accessors?.[skin.inverseBindMatrices];
  assert(inverseAccessor && inverseAccessor.type === 'MAT4' && inverseAccessor.count === skin.joints.length,
    filename + ': inverse bind matrices do not match the joint count');

  const skinReport = checkSkinWeights(gltf, bin, skin, filename);
  const animations = new Map((gltf.animations || []).map(animation => [
    animation.name,
    { name: animation.name, duration: clipDuration(gltf, animation, filename) }
  ]));
  for (const [name, expected] of Object.entries(REQUIRED_CLIPS)) {
    const clip = animations.get(name);
    assert(clip, filename + ': required animation clip missing: ' + name);
    assert(Math.abs(clip.duration - expected) <= TOLERANCE_SECONDS,
      filename + ': clip ' + name + ' duration ' + clip.duration + ' differs from expected ' + expected);
  }

  const creator = gltf.extras?.characterCreator;
  assert(creator && creator.rig === 'mpfb-game_engine', filename + ': CharacterCreator rig provenance is missing');
  assert(String(gltf.asset?.copyright || '').includes('CC0 1.0'),
    filename + ': CC0 1.0 copyright statement is missing from GLB metadata');
  assert(Array.isArray(creator.credits?.sources) &&
    creator.credits.sources.some(source => source.license === 'CC0-1.0'),
    filename + ': CC0 source credits are missing from GLB metadata');

  return {
    filename,
    bytes: buffer.length,
    sha256: createHash('sha256').update(buffer).digest('hex'),
    rig: creator.rig,
    joints: skin.joints.length,
    ...skinReport,
    clips: Object.values(REQUIRED_CLIPS).map((expected, index) => {
      const name = Object.keys(REQUIRED_CLIPS)[index];
      return { name, duration: animations.get(name).duration };
    }),
    license: 'CC0-1.0',
    characterSettings: creator.settings
  };
}

const files = process.argv.slice(2);
assert(files.length === 2, 'Usage: node validate_character_glb.mjs <character-01.glb> <character-02.glb>');
const reports = [];
for (const file of files) reports.push(await inspect(file));
assert(reports[0].sha256 !== reports[1].sha256, 'The two GLB files are byte-identical');
assert(reports[0].characterSettings?.sex !== reports[1].characterSettings?.sex ||
  reports[0].characterSettings?.hair !== reports[1].characterSettings?.hair,
  'The two GLB character settings are not distinct');

const manifest = {
  schema_version: '1.0.0',
  validation: 'passed',
  source_commit: process.env.CHARACTER_SOURCE_COMMIT || null,
  playcanvas_engine: '2.24.2 (validated separately by the PlayCanvas browser harness)',
  characters: reports
};
const outputPath = path.resolve(process.env.CHARACTER_OUTPUT_DIR || 'artifacts/characters', 'character-validation.json');
await fs.writeFile(outputPath, JSON.stringify(manifest, null, 2) + '\n');
console.log('CHARACTER_GLB_VALIDATION_OK files=2 joints=53 clips=idle,walk,run');
