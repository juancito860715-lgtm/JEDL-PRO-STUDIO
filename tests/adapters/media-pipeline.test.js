import test from "node:test";
import assert from "node:assert/strict";
import { buildFfprobeArgs, buildFfmpegTranscodeArgs, createFfmpegAdapter } from "../../src/adapters/media/ffmpeg.js";

const profile = { width: 1280, height: 720, container: "mp4", videoCodec: "h264", audioCodec: "aac", frameRate: { numerator: 30, denominator: 1 } };

test("FFmpeg arguments are structured argv and cannot be supplied by StoryScript", () => {
  const args = buildFfmpegTranscodeArgs({ inputUri: "/tmp/source.mov", outputUri: "/tmp/final.mp4", profile });
  assert.ok(Array.isArray(args));
  assert.ok(args.includes("-n"));
  assert.ok(args.includes("libx264"));
  assert.ok(args.includes("aac"));
  assert.equal(args.at(-1), "/tmp/final.mp4");
  assert.deepEqual(buildFfprobeArgs("/tmp/final.mp4").slice(0, 2), ["-v", "error"]);
  assert.throws(() => buildFfmpegTranscodeArgs({ inputUri: "x", outputUri: "y", profile: { ...profile, videoCodec: "unknown" } }), /reviewed MP4/);
  assert.throws(() => buildFfprobeArgs("bad\0path"), /safe string/);
});

test("media adapter probes, transcodes and independently decode-scans output", async () => {
  const invocations = [];
  const adapter = createFfmpegAdapter({
    runProcess: async (tool, args) => {
      invocations.push({ tool, args });
      if (tool === "ffprobe") return { exitCode: 0, stdout: JSON.stringify({
        streams: [{ codec_type: "video", codec_name: "h264", width: 1280, height: 720, r_frame_rate: "30/1" }, { codec_type: "audio", codec_name: "aac" }],
        format: { duration: "10.0" },
      }) };
      return { exitCode: 0, stdout: "", stderr: "" };
    },
  });
  const result = await adapter.transcode({ inputUri: "/tmp/in.mov", outputUri: "/tmp/out.mp4", profile, expectedDurationUs: 10_000_000, requireAudio: true });
  assert.equal(result.report.valid, true);
  assert.equal(result.report.decodeScan, "passed");
  assert.deepEqual(invocations.map((item) => item.tool), ["ffmpeg", "ffprobe", "ffmpeg"]);
  assert.ok(invocations.every((item) => Array.isArray(item.args)));
});
