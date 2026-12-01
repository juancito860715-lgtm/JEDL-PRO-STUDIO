const validInt=(v)=>Number.isSafeInteger(v)&&v>=0;
export function compareEvents(a,b){if(a.atUs!==b.atUs)return a.atUs-b.atUs;return a.id<b.id?-1:a.id>b.id?1:0;}
export function createTimelineSchedule(scene){if(!scene||!Array.isArray(scene.events))throw new TypeError("A scene with an events array is required.");return Object.freeze([...scene.events].sort(compareEvents));}
export function eventsAtTime(schedule,timeUs){
  if(!validInt(timeUs))throw new RangeError("timeUs must be a non-negative safe integer.");
  return schedule.filter(e=>{const d=e.durationUs??0;return d===0?e.atUs===timeUs:e.atUs<=timeUs&&timeUs<e.atUs+d;});
}
export function frameIndexAt(timeUs,frameRate){
  if(!validInt(timeUs)||!Number.isSafeInteger(frameRate?.numerator)||frameRate.numerator<=0||!Number.isSafeInteger(frameRate?.denominator)||frameRate.denominator<=0)throw new RangeError("timeUs and rational frame-rate values must be positive safe integers.");
  const n=BigInt(timeUs)*BigInt(frameRate.numerator)/(1_000_000n*BigInt(frameRate.denominator));const out=Number(n);
  if(!Number.isSafeInteger(out))throw new RangeError("Frame index exceeds the safe integer range.");return out;
}
export function audioSampleIndexAt(timeUs,sampleRate){
  if(!validInt(timeUs)||!Number.isSafeInteger(sampleRate)||sampleRate<=0)throw new RangeError("timeUs and sampleRate must be positive safe integers.");
  const n=BigInt(timeUs)*BigInt(sampleRate)/1_000_000n;const out=Number(n);
  if(!Number.isSafeInteger(out))throw new RangeError("Audio sample index exceeds the safe integer range.");return out;
}
