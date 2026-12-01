import { diagnostic, throwIfDiagnostics } from "../diagnostics.js";
function freezeDeep(v){if(v&&typeof v==="object"&&!Object.isFrozen(v)){Object.freeze(v);for(const child of Object.values(v))freezeDeep(child);}return v;}
export function buildSceneGraph(scene,{characters=[],assets=[]}={}){
  const issues=[];const characterIds=new Set(characters.map(x=>x.id));const assetIds=new Set(assets.map(x=>x.id));
  if(!scene||!Array.isArray(scene.entities))issues.push(diagnostic("SCENE_GRAPH_INVALID","Scene must contain an entities array.","$.scene.entities"));
  else for(const [i,e] of scene.entities.entries()){
    if(e.kind==="character"&&!characterIds.has(e.refId))issues.push(diagnostic("SCENE_GRAPH_CHARACTER_MISSING",`Missing character "${e.refId}".`,`$.scene.entities[${i}].refId`));
    if(e.kind!=="character"&&!assetIds.has(e.refId))issues.push(diagnostic("SCENE_GRAPH_ASSET_MISSING",`Missing asset "${e.refId}".`,`$.scene.entities[${i}].refId`));
  }
  throwIfDiagnostics(issues,"Scene graph could not be built.");
  const entities=[...scene.entities].sort((a,b)=>(a.layer??0)-(b.layer??0)||(a.id<b.id?-1:a.id>b.id?1:0)).map(e=>freezeDeep({...e,transform:e.transform?{...e.transform}:{}}));
  const byId=new Map(entities.map(e=>[e.id,e]));
  return Object.freeze({sceneId:scene.id,environmentAssetId:scene.environmentAssetId??null,entities:Object.freeze(entities),getEntity(id){return byId.get(id)??null;},listEntities(){return entities;}});
}
