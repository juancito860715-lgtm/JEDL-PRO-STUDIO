import test from "node:test";
import assert from "node:assert/strict";
import { buildFfprobeArgs, buildFfmpegTranscodeArgs, createFfmpegAdapter } from "../../src/adapters/media/ffmpeg.js";
const profile = { width: 1280, height: 720, container: "mp4", videoCodec: "h264", audioCodec: "aac",
  licenseProfile: "lgpl-no-gpl", platform: "ios", frameRate: { numerator: 30, denominator: 1 } };
const metadata = (overrides = {}) => ({ streams: [
  { codec_type: "video", codec_name: "h264", width: 1280, height: 720, r_frame_rate: "30/1", ...overrides },
  { codec_type: "audio", codec_name: "aac" }], format: { duration: "10.0" } });
test("FFmpeg argv selects platform H.264 hardware encoder and excludes GPL libx264", () => {
  const args = buildFfmpegTranscodeArgs({ inputUri: "/tmp/source.mov", outputUri: "/tmp/final.mp4", profile });
  assert.ok(args.includes("-n")); assert.ok(args.includes("h264_videotoolbox")); assert.ok(!args.includes("libx264"));
  const android = buildFfmpegTranscodeArgs({ inputUri: "in", outputUri: "out", profile: { ...profile, platform: "android" } });
  assert.ok(android.includes("h264_mediacodec")); assert.ok(android.includes("aac"));
  assert.deepEqual(buildFfprobeArgs("/tmp/final.mp4").slice(0, 2), ["-v", "error"]);
  assert.throws(() => buildFfmpegTranscodeArgs({ inputUri: "x", outputUri: "y", profile: { ...profile, platform: "unknown" } }), /ios or android/);
  assert.throws(() => buildFfmpegTranscodeArgs({ inputUri: "x", outputUri: "y", profile: { ...profile, licenseProfile: "gpl" } }), /LGPL\/no-GPL/);
  assert.throws(() => buildFfprobeArgs("bad\0path"), /safe string/);
});
test("media adapter probes, transcodes and independently decode-scans output through host bridge", async () => {
  const invocations = [], adapter = createFfmpegAdapter({ runTool: async (tool, args) => {
    invocations.push({ tool, args });
    if (tool === "ffprobe") return { exitCode: 0, stdout: JSON.stringify(metadata()) };
    return { exitCode: 0, stdout: "", stderr: "" };
  }});
  const result = await adapter.transcode({ inputUri: "/tmp/in.mov", outputUri: "/tmp/out.mp4", profile, expectedDurationUs: 10_000_000, requireAudio: true });
  assert.equal(result.report.valid, true); assert.equal(result.report.decodeScan, "passed");
  assert.deepEqual(invocations.map((item) => item.tool), ["ffmpeg", "ffprobe", "ffmpeg"]);
  assert.ok(invocations.every((item) => Array.isArray(item.args)));
});
test("validation fails closed when required codec or frame-rate metadata is absent or wrong", async (t) => {
  for (const [label, broken, expected] of [
    ["missing video codec", { codec_name: undefined }, /codec metadata is missing/],
    ["wrong video codec", { codec_name: "hevc" }, /not H.264/],
    ["missing frame rate", { r_frame_rate: undefined }, /frame-rate metadata is missing/],
    ["wrong frame rate", { r_frame_rate: "24/1" }, /frame-rate metadata is missing/],
  ]) await t.test(label, async () => {
    const adapter = createFfmpegAdapter({ runTool: async (tool) => tool === "ffprobe"
      ? { exitCode: 0, stdout: JSON.stringify(metadata(broken)) } : { exitCode: 0, stdout: "", stderr: "" } });
    await assert.rejects(adapter.validate("/tmp/out.mp4", profile), expected);
  });
  const adapter = createFfmpegAdapter({ runTool: async (tool) => tool === "ffprobe"
    ? { exitCode: 0, stdout: JSON.stringify(metadata({})) } : { exitCode: 0, stdout: "", stderr: "" } });
  await assert.rejects(adapter.validate("/tmp/out.mp4", profile, { requireAudio: true }).then(async () => {
    const badAudio = createFfmpegAdapter({ runTool: async () => ({ exitCode: 0, stdout: JSON.stringify({ streams: [
      { codec_type: "video", codec_name: "h264", width: 1280, height: 720, r_frame_rate: "30/1" },
      { codec_type: "audio" }], format: { duration: "10" } }) }) });
    return badAudio.validate("/tmp/out.mp4", profile, { requireAudio: true });
  }), /audio codec metadata is missing/);
});
