import fs from 'node:fs/promises';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { chromium } from 'playwright';

const outputDir = path.resolve(process.env.CHARACTER_OUTPUT_DIR || 'artifacts/characters');
const viewerUrl = process.env.CHARACTER_VIEWER_URL;
const sourceCommit = process.env.CHARACTER_SOURCE_COMMIT || '852e48f316b90a0937234886630e4fb4cdfd1f78';
if (!viewerUrl) throw new Error('CHARACTER_VIEWER_URL is required');

const clips = ['idle', 'walk', 'run'];
const exportOptions = {
  shape: 'baked',
  pose: 'rest',
  animations: clips,
  fps: 60,
  textureSize: 0,
  clothing: true,
  hair: true,
  eyes: true,
  teeth: true,
  tongue: true,
  brows: true,
  lashes: true,
  removeHiddenSkin: true,
  merge: false,
  dynamicMorphs: true,
  quantize: 'auto'
};

const profiles = [
  {
    id: 'jedl-character-01',
    filename: 'jedl-character-01.glb',
    settings: {
      format: 'charactercreator.character',
      version: 1,
      sex: 'male',
      values: {},
      colors: {
        skin: '#c99a80',
        eyeColor: '#4a2f19',
        hairColor: '#25201c',
        browColor: '#25201c'
      },
      hair: 'short02',
      outfit: ['tshirt', 'jeans', 'shoes'],
      clothColors: {
        tshirt: { primary: '#244c78', secondary: '#d9e2ee' },
        jeans: { primary: '#344e70' },
        shoes: { primary: '#49372b', secondary: '#d9d9d9' }
      }
    }
  },
  {
    id: 'jedl-character-02',
    filename: 'jedl-character-02.glb',
    settings: {
      format: 'charactercreator.character',
      version: 1,
      sex: 'female',
      values: {},
      colors: {
        skin: '#986a52',
        eyeColor: '#3d5a4c',
        hairColor: '#171717',
        browColor: '#171717'
      },
      hair: 'bob02',
      outfit: ['tshirt', 'jeans', 'shoes'],
      clothColors: {
        tshirt: { primary: '#6c3545', secondary: '#e4d8d0' },
        jeans: { primary: '#273f5b' },
        shoes: { primary: '#3b302b', secondary: '#dedede' }
      }
    }
  }
];

await fs.mkdir(outputDir, { recursive: true });
const browser = await chromium.launch({
  headless: true,
  args: [
    '--no-sandbox',
    '--disable-dev-shm-usage',
    '--use-gl=angle',
    '--use-angle=swiftshader',
    '--enable-webgl',
    '--ignore-gpu-blocklist'
  ]
});

const pageErrors = [];
const page = await browser.newPage({ acceptDownloads: true, viewport: { width: 1280, height: 900 } });
page.on('pageerror', error => pageErrors.push(error.message));

try {
  await page.goto(viewerUrl, { waitUntil: 'domcontentloaded', timeout: 120000 });
  await page.waitForFunction(
    () => window.__ready === true &&
      typeof window.__loadSettings === 'function' &&
      typeof window.__export === 'function',
    { timeout: 120000 }
  );

  const initialStatus = await page.locator('#status').textContent().catch(() => '');
  if (initialStatus?.toLowerCase().includes('could not load')) {
    throw new Error('CharacterCreator viewer failed to boot: ' + initialStatus);
  }

  const outputs = [];
  for (const profile of profiles) {
    const state = await page.evaluate(async settings => {
      await window.__loadSettings(settings);
      return {
        sex: window.__values().sex,
        hair: window.__values().hair,
        outfit: window.__clothingState().outfit
      };
    }, profile.settings);

    if (state.sex !== profile.settings.sex || state.hair !== profile.settings.hair) {
      throw new Error(profile.id + ': restored character settings do not match the requested profile');
    }
    for (const item of profile.settings.outfit) {
      if (!state.outfit.includes(item)) throw new Error(profile.id + ': missing worn clothing item ' + item);
    }

    const downloadPromise = page.waitForEvent('download', { timeout: 120000 });
    await page.evaluate(async ({ filename, options }) => {
      const buffer = await window.__export(options);
      if (!(buffer instanceof ArrayBuffer) || buffer.byteLength < 1024) {
        throw new Error('CharacterCreator returned an empty or invalid GLB buffer');
      }
      const blob = new Blob([buffer], { type: 'model/gltf-binary' });
      const url = URL.createObjectURL(blob);
      const anchor = document.createElement('a');
      anchor.href = url;
      anchor.download = filename;
      document.body.appendChild(anchor);
      anchor.click();
      anchor.remove();
      setTimeout(() => URL.revokeObjectURL(url), 10000);
    }, { filename: profile.filename, options: exportOptions });

    const download = await downloadPromise;
    const filePath = path.join(outputDir, profile.filename);
    await download.saveAs(filePath);
    const bytes = await fs.readFile(filePath);
    outputs.push({
      id: profile.id,
      filename: profile.filename,
      bytes: bytes.length,
      sha256: createHash('sha256').update(bytes).digest('hex'),
      settings: state,
      sourceSettings: profile.settings
    });
    console.log('CHARACTER_EXPORTED ' + profile.id + ' bytes=' + bytes.length);
  }

  if (outputs.length !== 2 || outputs[0].sha256 === outputs[1].sha256) {
    throw new Error('Expected two distinct character GLB files');
  }
  if (pageErrors.length) throw new Error('Viewer page errors: ' + pageErrors.join(' | '));

  const manifest = {
    schema_version: '1.0.0',
    source: {
      repository: 'https://github.com/kblood/CharacterCreator',
      commit: sourceCommit,
      code_license: 'GPL-3.0-or-later (executed as an external build tool; not vendored)',
      generated_asset_license: 'CC0-1.0',
      makehuman_asset_license: 'CC0-1.0'
    },
    export: {
      format: 'glTF 2.0 binary (.glb)',
      rig: 'mpfb-game_engine',
      expected_joint_count: 53,
      clips,
      fps: exportOptions.fps,
      export_options: exportOptions
    },
    outputs
  };
  await fs.writeFile(path.join(outputDir, 'character-export-manifest.json'), JSON.stringify(manifest, null, 2) + '\n');
  console.log('CHARACTER_EXPORT_OK outputs=2 clips=idle,walk,run');
} finally {
  await browser.close();
}
