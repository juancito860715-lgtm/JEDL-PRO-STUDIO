import test from "node:test";
import assert from "node:assert/strict";
import { buildFfprobeArgs, buildFfmpegTranscodeArgs, createFfmpegAdapter } from "../../src/adapters/media/ffmpeg.js";

const profile = {
  width: 1280, height: 720, container: "mp4", videoCodec: "h264", audioCodec: "aac",
  licenseProfile: "lgpl-no-gpl", platform: "ios", frameRate: { numerator: 30, denominator: 1 }
};
const frameList = (count = 900, timestampAt = (index) => index / 30) =>
  Array.from({ length: count }, (_, index) => ({
    media_type: "video",
    best_effort_timestamp_time: timestampAt(index).toFixed(6)
  }));
const metadata = ({ video = {}, audio = { codec_type: "audio", codec_name: "aac" }, frames = frameList() } = {}) => ({
  streams: [
    { codec_type: "video", codec_name: "h264", width: 1280, height: 720,
      r_frame_rate: "30/1", avg_frame_rate: "30/1", nb_read_frames: "900", ...video },
    ...(audio ? [audio] : [])
  ],
  frames,
  format: { duration: "30.0" }
});
const adapterFor = (meta, ffmpegResult = { exitCode: 0, stdout: "", stderr: "" }) =>
  createFfmpegAdapter({ runTool: async (tool) => tool === "ffprobe"
    ? { exitCode: 0, stdout: JSON.stringify(meta) }
    : ffmpegResult });

test("FFmpeg argv selects platform H.264 hardware encoder and excludes GPL libx264", () => {
  const args = buildFfmpegTranscodeArgs({ inputUri: "/tmp/source.mov", outputUri: "/tmp/final.mp4", profile });
  assert.ok(args.includes("-n"));
  assert.ok(args.includes("h264_videotoolbox"));
  assert.ok(!args.includes("libx264"));
  const android = buildFfmpegTranscodeArgs({
    inputUri: "in", outputUri: "out", profile: { ...profile, platform: "android" }
  });
  assert.ok(android.includes("h264_mediacodec"));
  assert.ok(android.includes("aac"));
  assert.deepEqual(buildFfprobeArgs("/tmp/final.mp4").slice(0, 2), ["-v", "error"]);
  assert.ok(buildFfprobeArgs("/tmp/final.mp4").includes("-count_frames"));
  assert.ok(buildFfprobeArgs("/tmp/final.mp4").includes("-show_frames"));
  assert.throws(() => buildFfmpegTranscodeArgs({
    inputUri: "x", outputUri: "y", profile: { ...profile, platform: "unknown" }
  }), /ios or android/);
  assert.throws(() => buildFfmpegTranscodeArgs({
    inputUri: "x", outputUri: "y", profile: { ...profile, licenseProfile: "gpl" }
  }), /LGPL\/no-GPL/);
  assert.throws(() => buildFfprobeArgs("bad" + String.fromCharCode(0) + "path"), /safe string/);
});

test("media adapter transcodes, probes CFR frame count and performs a strict decode scan", async () => {
  const invocations = [];
  const adapter = createFfmpegAdapter({ runTool: async (tool, args) => {
    invocations.push({ tool, args });
    if (tool === "ffprobe") return { exitCode: 0, stdout: JSON.stringify(metadata()) };
    return { exitCode: 0, stdout: "", stderr: "" };
  }});
  const result = await adapter.transcode({
    inputUri: "/tmp/in.mov", outputUri: "/tmp/out.mp4", profile,
    expectedDurationUs: 30_000_000, requireAudio: true
  });
  assert.equal(result.report.valid, true);
  assert.equal(result.report.frameCount, 900);
  assert.equal(result.report.decodeScan, "passed");
  assert.deepEqual(invocations.map((item) => item.tool), ["ffmpeg", "ffprobe", "ffmpeg"]);
  assert.ok(invocations[2].args.includes("-xerror"));
  assert.ok(invocations.every((item) => Array.isArray(item.args)));
});

test("decode scan rejects stderr even when the host reports exit code zero", async () => {
  const adapter = adapterFor(metadata(), {
    exitCode: 0, stdout: "", stderr: "corrupt decoded frame detected"
  });
  await assert.rejects(adapter.validate("/tmp/out.mp4", profile), /decode scan reported stderr/);
});

test("validation rejects missing or incorrect codec and frame-rate metadata", async (t) => {
  const cases = [
    ["missing video codec", { video: { codec_name: undefined } }, /codec metadata is missing/],
    ["wrong video codec", { video: { codec_name: "hevc" } }, /not H.264/],
    ["missing r_frame_rate", { video: { r_frame_rate: undefined } }, /frame-rate metadata is missing/],
    ["wrong r_frame_rate", { video: { r_frame_rate: "24/1" } }, /frame-rate metadata is missing/],
    ["missing avg_frame_rate", { video: { avg_frame_rate: undefined } }, /frame-rate metadata is missing/],
    ["wrong avg_frame_rate", { video: { avg_frame_rate: "24/1" } }, /frame-rate metadata is missing/]
  ];
  for (const [name, overrides, expected] of cases) {
    await t.test(name, async () => {
      await assert.rejects(adapterFor(metadata(overrides)).validate("/tmp/out.mp4", profile), expected);
    });
  }
});

test("validation rejects a frame count different from the expected 900 frames", async (t) => {
  await t.test("ffprobe decoded-frame count is short", async () => {
    const meta = metadata({ video: { nb_read_frames: "899" } });
    await assert.rejects(adapterFor(meta).validate("/tmp/out.mp4", profile), /frame count is missing or does not match/);
  });
  await t.test("per-frame list is short", async () => {
    const meta = metadata({ frames: frameList(899) });
    await assert.rejects(adapterFor(meta).validate("/tmp/out.mp4", profile), /timestamp list is missing/);
  });
});

test("validation rejects variable or invalid frame timestamps", async (t) => {
  await t.test("variable frame cadence", async () => {
    const meta = metadata({ frames: frameList(900, (index) => index === 450 ? index / 30 + 0.01 : index / 30) });
    await assert.rejects(adapterFor(meta).validate("/tmp/out.mp4", profile), /cadence is not constant/);
  });
  await t.test("missing frame timestamp", async () => {
    const frames = frameList();
    frames[25].best_effort_timestamp_time = "not-a-time";
    await assert.rejects(adapterFor(metadata({ frames })).validate("/tmp/out.mp4", profile), /missing a valid presentation timestamp/);
  });
});

test("audio requirements fail closed for missing and non-AAC streams", async (t) => {
  await t.test("required audio stream is absent", async () => {
    await assert.rejects(
      adapterFor(metadata({ audio: null })).validate("/tmp/out.mp4", profile, { requireAudio: true }),
      /missing its required audio stream/
    );
  });
  await t.test("audio stream uses a non-AAC codec", async () => {
    await assert.rejects(
      adapterFor(metadata({ audio: { codec_type: "audio", codec_name: "mp3" } }))
        .validate("/tmp/out.mp4", profile, { requireAudio: true }),
      /not AAC/
    );
  });
});
