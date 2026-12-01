import { CoreValidationError, diagnostic, throwIfDiagnostics } from "../diagnostics.js";
const clone=(v)=>JSON.parse(JSON.stringify(v));
export class AssetRegistry{
  #assets=new Map();
  constructor(assets=[]){
    const issues=[];
    for(const [i,a] of assets.entries()){
      if(!a||typeof a!=="object"||typeof a.id!=="string"||!a.id.trim()){issues.push(diagnostic("ASSET_REGISTRY_ID_INVALID","Each asset requires a non-empty ID.",`$.assets[${i}].id`));continue;}
      if(this.#assets.has(a.id)){issues.push(diagnostic("ASSET_REGISTRY_DUPLICATE_ID",`Duplicate asset ID "${a.id}".`,`$.assets[${i}].id`));continue;}
      this.#assets.set(a.id,clone(a));
    }
    for(const [id,a] of this.#assets)for(const dep of a.dependencies??[])if(!this.#assets.has(dep))issues.push(diagnostic("ASSET_DEPENDENCY_MISSING",`Asset "${id}" depends on missing asset "${dep}".`,`$.assets[${id}].dependencies`));
    throwIfDiagnostics(issues,"Asset registry contains invalid records.");this.#assertAcyclic();
  }
  #assertAcyclic(){
    const visiting=new Set(),visited=new Set();
    const visit=(id,stack)=>{if(visiting.has(id))throw new CoreValidationError("Asset dependency cycle detected.",[diagnostic("ASSET_DEPENDENCY_CYCLE",`Dependency cycle: ${[...stack,id].join(" -> ")}.`,`$.assets[${id}].dependencies`)]);if(visited.has(id))return;visiting.add(id);for(const dep of this.#assets.get(id)?.dependencies??[])visit(dep,[...stack,id]);visiting.delete(id);visited.add(id);};
    for(const id of this.#assets.keys())visit(id,[]);
  }
  has(id){return this.#assets.has(id);}
  get(id){const a=this.#assets.get(id);return a?clone(a):null;}
  require(id){const a=this.get(id);if(!a)throw new CoreValidationError(`Asset "${id}" was not found.`,[diagnostic("ASSET_NOT_FOUND",`Asset "${id}" was not found.`,`$.assets[${id}]`)]);return a;}
  list({kind}={}){return [...this.#assets.values()].filter(a=>kind===undefined||a.kind===kind).sort((a,b)=>a.id<b.id?-1:a.id>b.id?1:0).map(clone);}
  dependenciesOf(id){return [...(this.require(id).dependencies??[])];}
  dependentsOf(id){this.require(id);return this.list().filter(a=>(a.dependencies??[]).includes(id)).map(a=>a.id);}
  dependencyOrder(ids=[...this.#assets.keys()]){const out=[],seen=new Set();const visit=id=>{this.require(id);if(seen.has(id))return;seen.add(id);for(const dep of this.dependenciesOf(id).sort())visit(dep);out.push(id);};for(const id of [...ids].sort())visit(id);return out;}
  verifyContentHash(id,actualHash){const a=this.require(id);if(!a.contentHash)return Object.freeze({status:"not-declared",matches:null});const valid=typeof actualHash==="string"&&/^[a-fA-F0-9]{64}$/.test(actualHash);const matches=valid&&a.contentHash.toLowerCase()===actualHash.toLowerCase();return Object.freeze({status:matches?"match":"mismatch",matches});}
  rightsStatus(id){return this.require(id).rights?.status??"unverified";}
}
