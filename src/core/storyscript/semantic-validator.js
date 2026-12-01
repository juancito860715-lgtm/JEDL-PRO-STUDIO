import { diagnostic } from "../diagnostics.js";
const isRecord = (v) => v !== null && typeof v === "object" && !Array.isArray(v);
const isSafeTime = (v) => Number.isSafeInteger(v) && v >= 0;
const isVector = (v, n) => Array.isArray(v) && v.length === n && v.every((x) => typeof x === "number" && Number.isFinite(x));
function overlaps(a, b) {
  const ae=a.atUs+(a.durationUs??0), be=b.atUs+(b.durationUs??0);
  if(a.atUs===b.atUs&&((a.durationUs??0)===0||(b.durationUs??0)===0)) return true;
  return a.atUs<be&&b.atUs<ae;
}
export function validateStoryScript(project) {
  const issues=[]; const add=(c,m,p,d)=>issues.push(diagnostic(c,m,p,d));
  if(!isRecord(project)) return [diagnostic("PROJECT_NOT_OBJECT","The project root must be a JSON object.","$")];
  if(project.schemaVersion!=="0.1.0") add("UNSUPPORTED_SCHEMA_VERSION","Only StoryScript 0.1.0 is supported by this core.","$.schemaVersion");
  if(!isRecord(project.project)) add("PROJECT_METADATA_REQUIRED","project metadata is required.","$.project");
  if(!isRecord(project.settings?.timebase)) add("TIMEBASE_REQUIRED","settings.timebase is required.","$.settings.timebase");
  for(const [key,label] of [["assets","ASSETS_ARRAY_REQUIRED"],["characters","CHARACTERS_ARRAY_REQUIRED"],["scenes","SCENES_ARRAY_REQUIRED"],["outputProfiles","OUTPUT_PROFILES_ARRAY_REQUIRED"]])
    if(!Array.isArray(project[key])) add(label,`${key} must be an array.`,`$.${key}`);
  if(issues.length) return issues;
  const ids=new Map();
  const registerId=(value,path)=>{
    if(typeof value!=="string"||!value.trim()){add("ID_REQUIRED","A non-empty stable ID is required.",path);return false;}
    if(ids.has(value)){add("DUPLICATE_ID",`ID "${value}" is already used at ${ids.get(value)}.`,path,{duplicateOf:ids.get(value)});return false;}
    ids.set(value,path);return true;
  };
  registerId(project.project.id,"$.project.id");
  if(typeof project.project.name!=="string"||!project.project.name.trim()) add("PROJECT_NAME_REQUIRED","project.name must be a non-empty string.","$.project.name");
  const tb=project.settings.timebase;
  if(tb.unit!=="microseconds") add("TIME_UNIT_INVALID","The canonical time unit must be microseconds.","$.settings.timebase.unit");
  if(!isRecord(tb.frameRate)||!Number.isSafeInteger(tb.frameRate.numerator)||tb.frameRate.numerator<=0||!Number.isSafeInteger(tb.frameRate.denominator)||tb.frameRate.denominator<=0) add("FRAME_RATE_INVALID","frameRate must contain positive integer numerator and denominator.","$.settings.timebase.frameRate");
  if(!Number.isSafeInteger(tb.audioSampleRate)||tb.audioSampleRate<=0) add("AUDIO_SAMPLE_RATE_INVALID","audioSampleRate must be a positive integer.","$.settings.timebase.audioSampleRate");
  const assets=new Map();
  project.assets.forEach((a,i)=>{
    const p=`$.assets[${i}]`; if(!isRecord(a)){add("ASSET_NOT_OBJECT","Asset must be an object.",p);return;}
    registerId(a.id,`${p}.id`); if(typeof a.id==="string") assets.set(a.id,a);
    if(typeof a.uri!=="string"||!a.uri.trim()) add("ASSET_URI_REQUIRED","Asset URI is required.",`${p}.uri`);
    if(typeof a.source!=="string"||!a.source.trim()) add("ASSET_SOURCE_REQUIRED","Asset source is required.",`${p}.source`);
    if(!isRecord(a.rights)||!["user-owned","public-domain","licensed","unverified","restricted"].includes(a.rights.status)) add("ASSET_RIGHTS_INVALID","Asset rights.status must be a recognized rights state.",`${p}.rights`);
    if(a.contentHash!==undefined&&(typeof a.contentHash!=="string"||!/^[a-fA-F0-9]{64}$/.test(a.contentHash))) add("ASSET_HASH_INVALID","contentHash must be a 64-character SHA-256 hex digest.",`${p}.contentHash`);
    if(a.dependencies!==undefined&&(!Array.isArray(a.dependencies)||a.dependencies.some(x=>typeof x!=="string"||!x.trim()))) add("ASSET_DEPENDENCIES_INVALID","dependencies must be an array of non-empty asset IDs.",`${p}.dependencies`);
  });
  for(const [id,a] of assets) for(const dep of a.dependencies??[]){
    if(!assets.has(dep)) add("ASSET_DEPENDENCY_MISSING",`Asset "${id}" depends on missing asset "${dep}".`,`$.assets[${id}].dependencies`);
    if(dep===id) add("ASSET_DEPENDENCY_CYCLE",`Asset "${id}" cannot depend on itself.`,`$.assets[${id}].dependencies`);
  }
  const state=new Map();
  const visit=(id,stack=[])=>{
    if(state.get(id)==="done") return;
    if(state.get(id)==="visiting"){add("ASSET_DEPENDENCY_CYCLE",`Asset dependency cycle: ${[...stack,id].join(" -> ")}.`,"$.assets");return;}
    state.set(id,"visiting");
    for(const dep of assets.get(id)?.dependencies??[]) if(assets.has(dep)) visit(dep,[...stack,id]);
    state.set(id,"done");
  };
  for(const id of assets.keys()) visit(id);
  const characters=new Map();
  project.characters.forEach((c,i)=>{
    const p=`$.characters[${i}]`;if(!isRecord(c)){add("CHARACTER_NOT_OBJECT","Character must be an object.",p);return;}
    registerId(c.id,`${p}.id`);if(typeof c.id==="string") characters.set(c.id,c);
    if(!assets.has(c.assetId)) add("CHARACTER_ASSET_MISSING",`Character references missing asset "${c.assetId}".`,`${p}.assetId`);
    if(c.animationClips!==undefined&&(!Array.isArray(c.animationClips)||c.animationClips.some(x=>typeof x!=="string"||!x.trim()))) add("CHARACTER_CLIPS_INVALID","animationClips must contain non-empty clip names.",`${p}.animationClips`);
  });
  project.scenes.forEach((scene,si)=>{
    const sp=`$.scenes[${si}]`;if(!isRecord(scene)){add("SCENE_NOT_OBJECT","Scene must be an object.",sp);return;}
    registerId(scene.id,`${sp}.id`);
    if(!isSafeTime(scene.durationUs)||scene.durationUs<=0) add("SCENE_DURATION_INVALID","Scene durationUs must be a positive safe integer.",`${sp}.durationUs`);
    if(scene.environmentAssetId&&!assets.has(scene.environmentAssetId)) add("SCENE_ENVIRONMENT_MISSING",`Scene references missing environment asset "${scene.environmentAssetId}".`,`${sp}.environmentAssetId`);
    if(!Array.isArray(scene.entities)) add("SCENE_ENTITIES_REQUIRED","Scene entities must be an array.",`${sp}.entities`);
    if(!Array.isArray(scene.cameras)||scene.cameras.length===0) add("SCENE_CAMERAS_REQUIRED","Scene must declare at least one camera.",`${sp}.cameras`);
    if(!Array.isArray(scene.events)) add("SCENE_EVENTS_REQUIRED","Scene events must be an array.",`${sp}.events`);
    const entities=new Map();
    for(const [ei,e] of (scene.entities??[]).entries()){
      const p=`${sp}.entities[${ei}]`;if(!isRecord(e)){add("ENTITY_NOT_OBJECT","Entity must be an object.",p);continue;}
      registerId(e.id,`${p}.id`);if(typeof e.id==="string") entities.set(e.id,e);
      if(e.kind==="character"){if(!characters.has(e.refId)) add("ENTITY_CHARACTER_MISSING",`Entity references missing character "${e.refId}".`,`${p}.refId`);}
      else if(!assets.has(e.refId)) add("ENTITY_ASSET_MISSING",`Entity references missing asset "${e.refId}".`,`${p}.refId`);
      if(e.transform?.position!==undefined&&!isVector(e.transform.position,3)) add("ENTITY_POSITION_INVALID","Position must be a finite 3D vector.",`${p}.transform.position`);
      if(e.transform?.scale!==undefined&&!isVector(e.transform.scale,3)) add("ENTITY_SCALE_INVALID","Scale must be a finite 3D vector.",`${p}.transform.scale`);
      if(e.transform?.rotationQuaternion!==undefined&&!isVector(e.transform.rotationQuaternion,4)) add("ENTITY_ROTATION_INVALID","rotationQuaternion must be a finite 4D vector.",`${p}.transform.rotationQuaternion`);
    }
    const cameras=new Map();
    for(const [ci,c] of (scene.cameras??[]).entries()){
      const p=`${sp}.cameras[${ci}]`;if(!isRecord(c)){add("CAMERA_NOT_OBJECT","Camera must be an object.",p);continue;}
      registerId(c.id,`${p}.id`);if(typeof c.id==="string") cameras.set(c.id,c);
      if(!["perspective","orthographic"].includes(c.projection)) add("CAMERA_PROJECTION_INVALID","Camera projection must be perspective or orthographic.",`${p}.projection`);
    }
    const sceneEvents=[];
    for(const [ei,e] of (scene.events??[]).entries()){
      const p=`${sp}.events[${ei}]`;if(!isRecord(e)){add("EVENT_NOT_OBJECT","Event must be an object.",p);continue;}
      registerId(e.id,`${p}.id`);
      if(!isSafeTime(e.atUs)) add("EVENT_TIME_INVALID","atUs must be a non-negative safe integer in microseconds.",`${p}.atUs`);
      const duration=e.durationUs??0;
      if(!isSafeTime(duration)) add("EVENT_DURATION_INVALID","durationUs must be a non-negative safe integer.",`${p}.durationUs`);
      if(isSafeTime(e.atUs)&&isSafeTime(duration)&&isSafeTime(scene.durationUs)&&e.atUs+duration>scene.durationUs) add("EVENT_OUT_OF_SCENE",`Event "${e.id}" exceeds scene "${scene.id}" duration.`,p);
      if(isSafeTime(e.atUs)&&isSafeTime(duration)) sceneEvents.push(e);
      switch(e.type){
        case "character.transform":
          if(!characters.has(e.targetId)) add("EVENT_CHARACTER_MISSING",`Transform event targets missing character "${e.targetId}".`,`${p}.targetId`);
          if(!isVector(e.position,3)) add("EVENT_POSITION_INVALID","character.transform requires a finite 3D position.",`${p}.position`);
          break;
        case "character.animation":{
          const c=characters.get(e.targetId);
          if(!c) add("EVENT_CHARACTER_MISSING",`Animation event targets missing character "${e.targetId}".`,`${p}.targetId`);
          else if(!(c.animationClips??[]).includes(e.clip)) add("ANIMATION_CLIP_MISSING",`Character "${e.targetId}" does not declare clip "${e.clip}".`,`${p}.clip`);
          break;
        }
        case "camera.shot":
          if(!cameras.has(e.cameraId)) add("EVENT_CAMERA_MISSING",`Shot references missing camera "${e.cameraId}".`,`${p}.cameraId`);
          if(e.targetEntityId&&!entities.has(e.targetEntityId)) add("EVENT_ENTITY_MISSING",`Shot references missing entity "${e.targetEntityId}".`,`${p}.targetEntityId`);
          break;
        case "audio.cue":{
          const a=assets.get(e.assetId);
          if(!a||a.kind!=="audio") add("EVENT_AUDIO_ASSET_INVALID",`Audio cue references missing or non-audio asset "${e.assetId}".`,`${p}.assetId`);
          for(const field of ["fadeInUs","fadeOutUs"]) if(e[field]!==undefined&&!isSafeTime(e[field])) add("AUDIO_FADE_INVALID",`${field} must be a non-negative integer.`,`${p}.${field}`);
          if(e.durationUs!==undefined&&(e.fadeInUs??0)+(e.fadeOutUs??0)>e.durationUs) add("AUDIO_FADE_EXCEEDS_CUE","Audio fades cannot exceed cue duration.",p);
          break;
        }
        case "subtitle.cue":
          if(typeof e.text!=="string"||!e.text.trim()) add("SUBTITLE_TEXT_REQUIRED","Subtitle text must be non-empty.",`${p}.text`);
          if(e.speakerId&&!characters.has(e.speakerId)) add("SUBTITLE_SPEAKER_MISSING",`Subtitle references missing speaker "${e.speakerId}".`,`${p}.speakerId`);
          break;
        case "scene.transition":
          if(!["cut","crossfade","fade-to-black","wipe","dissolve"].includes(e.transition)) add("TRANSITION_INVALID","Unsupported scene transition.",`${p}.transition`);
          break;
        default:add("EVENT_TYPE_UNSUPPORTED",`Unsupported event type "${e.type}".`,`${p}.type`);
      }
    }
    for(let i=0;i<sceneEvents.length;i++) for(let j=i+1;j<sceneEvents.length;j++){
      const a=sceneEvents[i],b=sceneEvents[j];
      const sameTransform=a.type==="character.transform"&&b.type===a.type&&a.targetId===b.targetId;
      const sameCamera=a.type==="camera.shot"&&b.type===a.type&&a.cameraId===b.cameraId;
      if((sameTransform||sameCamera)&&overlaps(a,b)) add("EVENT_WRITE_CONFLICT",`Events "${a.id}" and "${b.id}" overlap on the same ${sameTransform?"character transform":"camera"}.`,`${sp}.events`,{eventIds:[a.id,b.id]});
    }
  });
  for(const [i,p] of project.outputProfiles.entries()){
    const path=`$.outputProfiles[${i}]`;if(!isRecord(p)){add("OUTPUT_PROFILE_NOT_OBJECT","Output profile must be an object.",path);continue;}
    registerId(p.id,`${path}.id`);
  }
  return issues;
}
