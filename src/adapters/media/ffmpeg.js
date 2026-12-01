const nonEmpty = (value, label) => {
  if (typeof value !== "string" || !value.trim() || value.includes("\0")) throw new TypeError(`${label} must be a non-empty safe string.`);
  return value;
};
const positiveInt = (value, label) => {
  if (!Number.isSafeInteger(value) || value <= 0) throw new RangeError(`${label} must be a positive safe integer.`);
  return value;
};

export function buildFfprobeArgs(inputUri) {
  return Object.freeze(["-v", "error", "-show_streams", "-show_format", "-of", "json", nonEmpty(inputUri, "inputUri")]);
}

export function buildFfmpegTranscodeArgs({ inputUri, outputUri, profile }) {
  nonEmpty(inputUri, "inputUri");
  nonEmpty(outputUri, "outputUri");
  if (!profile || profile.container !== "mp4" || profile.videoCodec !== "h264" || profile.audioCodec !== "aac") {
    throw new RangeError("Only the reviewed MP4/H.264/AAC output profile is supported by this adapter.");
  }
  const width = positiveInt(profile.width, "profile.width");
  const height = positiveInt(profile.height, "profile.height");
  const numerator = positiveInt(profile.frameRate?.numerator, "frameRate.numerator");
  const denominator = positiveInt(profile.frameRate?.denominator, "frameRate.denominator");
  const fps = `${numerator}/${denominator}`;
  return Object.freeze([
    "-nostdin", "-hide_banner", "-v", "error", "-n",
    "-i", inputUri,
    "-map", "0:v:0", "-map", "0:a?",
    "-c:v", "libx264", "-pix_fmt", "yuv420p",
    "-vf", `scale=${width}:${height}:force_original_aspect_ratio=decrease,pad=${width}:${height}:(ow-iw)/2:(oh-ih)/2`,
    "-r", fps, "-c:a", "aac", "-movflags", "+faststart", outputUri,
  ]);
}

export function createFfmpegAdapter({ runProcess }) {
  if (typeof runProcess !== "function") throw new TypeError("A host-provided native process bridge is required.");
  async function invoke(tool, args) {
    const result = await runProcess(tool, [...args]);
    if (!result || result.exitCode !== 0) throw new Error(`${tool} failed: ${result?.stderr ?? "no process result"}`);
    return result;
  }
  async function probe(inputUri) {
    const result = await invoke("ffprobe", buildFfprobeArgs(inputUri));
    try { return JSON.parse(result.stdout); }
    catch { throw new Error("ffprobe returned invalid JSON metadata."); }
  }
  async function validate(inputUri, profile, { expectedDurationUs, requireAudio = false } = {}) {
    const metadata = await probe(inputUri);
    const streams = Array.isArray(metadata.streams) ? metadata.streams : [];
    const video = streams.find((stream) => stream.codec_type === "video");
    const audio = streams.find((stream) => stream.codec_type === "audio");
    if (!video) throw new Error("Output has no video stream.");
    if (video.width !== profile.width || video.height !== profile.height) throw new Error("Output dimensions do not match the selected profile.");
    if (video.codec_name && video.codec_name !== "h264") throw new Error("Output video codec is not H.264.");
    const expectedRate = `${profile.frameRate.numerator}/${profile.frameRate.denominator}`;
    if (video.r_frame_rate && video.r_frame_rate !== expectedRate) throw new Error("Output frame rate does not match the selected profile.");
    if (requireAudio && !audio) throw new Error("Output is missing its required audio stream.");
    if (audio?.codec_name && audio.codec_name !== "aac") throw new Error("Output audio codec is not AAC.");
    if (expectedDurationUs !== undefined) {
      const duration = Number(metadata.format?.duration);
      const expected = expectedDurationUs / 1_000_000;
      const frameTolerance = profile.frameRate.denominator / profile.frameRate.numerator;
      if (!Number.isFinite(duration) || Math.abs(duration - expected) > frameTolerance) throw new Error("Output duration is outside one-frame tolerance.");
    }
    await invoke("ffmpeg", ["-nostdin", "-v", "error", "-i", nonEmpty(inputUri, "inputUri"), "-f", "null", "-"]);
    return Object.freeze({ valid: true, metadata, video, audio: audio ?? null, decodeScan: "passed" });
  }
  async function transcode({ inputUri, outputUri, profile, expectedDurationUs, requireAudio = false }) {
    await invoke("ffmpeg", buildFfmpegTranscodeArgs({ inputUri, outputUri, profile }));
    const report = await validate(outputUri, profile, { expectedDurationUs, requireAudio });
    return Object.freeze({ outputUri, report });
  }
  return Object.freeze({ probe, validate, transcode });
}
