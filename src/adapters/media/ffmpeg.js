const nonEmpty = (value, label) => {
  if (typeof value !== "string" || !value.trim() || value.includes("\0")) throw new TypeError(`${label} must be a non-empty safe string.`);
  return value;
};
const positiveInt = (value, label) => {
  if (!Number.isSafeInteger(value) || value <= 0) throw new RangeError(`${label} must be a positive safe integer.`);
  return value;
};
const encoderFor = (platform) => {
  if (platform === "ios") return "h264_videotoolbox";
  if (platform === "android") return "h264_mediacodec";
  throw new RangeError("The LGPL/no-GPL profile requires an explicit ios or android hardware encoder platform.");
};
const validateProfile = (profile) => {
  if (!profile || profile.container !== "mp4" || profile.videoCodec !== "h264" || profile.audioCodec !== "aac" || profile.licenseProfile !== "lgpl-no-gpl") {
    throw new RangeError("Only the reviewed LGPL/no-GPL MP4/H.264/AAC profile is supported.");
  }
  return { width: positiveInt(profile.width, "profile.width"), height: positiveInt(profile.height, "profile.height"),
    numerator: positiveInt(profile.frameRate?.numerator, "frameRate.numerator"),
    denominator: positiveInt(profile.frameRate?.denominator, "frameRate.denominator"),
    videoEncoder: encoderFor(profile.platform) };
};
export function buildFfprobeArgs(inputUri) {
  return Object.freeze(["-v", "error", "-show_streams", "-show_format", "-of", "json", nonEmpty(inputUri, "inputUri")]);
}
export function buildFfmpegTranscodeArgs({ inputUri, outputUri, profile }) {
  nonEmpty(inputUri, "inputUri"); nonEmpty(outputUri, "outputUri");
  const p = validateProfile(profile), fps = `${p.numerator}/${p.denominator}`;
  return Object.freeze(["-nostdin", "-hide_banner", "-v", "error", "-n", "-i", inputUri,
    "-map", "0:v:0", "-map", "0:a?", "-c:v", p.videoEncoder, "-pix_fmt", "yuv420p",
    "-vf", `scale=${p.width}:${p.height}:force_original_aspect_ratio=decrease,pad=${p.width}:${p.height}:(ow-iw)/2:(oh-ih)/2`,
    "-r", fps, "-c:a", "aac", "-movflags", "+faststart", outputUri]);
}
export function createFfmpegAdapter({ runTool }) {
  if (typeof runTool !== "function") throw new TypeError("A host-provided in-process media-tool bridge is required.");
  async function invoke(tool, args) {
    const result = await runTool(tool, [...args]);
    if (!result || result.exitCode !== 0) throw new Error(`${tool} failed: ${result?.stderr ?? "no process result"}`);
    return result;
  }
  async function probe(inputUri) {
    const result = await invoke("ffprobe", buildFfprobeArgs(inputUri));
    try { return JSON.parse(result.stdout); } catch { throw new Error("ffprobe returned invalid JSON metadata."); }
  }
  async function validate(inputUri, profile, { expectedDurationUs, requireAudio = false } = {}) {
    const p = validateProfile(profile), metadata = await probe(inputUri);
    const streams = Array.isArray(metadata.streams) ? metadata.streams : [];
    const video = streams.find((stream) => stream.codec_type === "video");
    const audio = streams.find((stream) => stream.codec_type === "audio");
    if (!video) throw new Error("Output has no video stream.");
    if (video.width !== p.width || video.height !== p.height) throw new Error("Output dimensions do not match the selected profile.");
    if (video.codec_name !== "h264") throw new Error("Output video codec metadata is missing or is not H.264.");
    const expectedRate = `${p.numerator}/${p.denominator}`;
    if (video.r_frame_rate !== expectedRate) throw new Error("Output frame-rate metadata is missing or does not match the selected profile.");
    if (requireAudio && !audio) throw new Error("Output is missing its required audio stream.");
    if (audio && audio.codec_name !== "aac") throw new Error("Output audio codec metadata is missing or is not AAC.");
    if (expectedDurationUs !== undefined) {
      const duration = Number(metadata.format?.duration), expected = expectedDurationUs / 1_000_000;
      const frameTolerance = p.denominator / p.numerator;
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
