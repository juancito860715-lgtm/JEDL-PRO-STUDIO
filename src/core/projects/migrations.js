import { CoreValidationError, diagnostic } from "../diagnostics.js";
const clone=(v)=>JSON.parse(JSON.stringify(v));
export class MigrationRegistry{
  #migrations=new Map();
  register(fromVersion,toVersion,migrate){
    if(!fromVersion||!toVersion||fromVersion===toVersion||typeof migrate!=="function")throw new TypeError("A migration requires distinct source/target versions and a function.");
    if(this.#migrations.has(fromVersion))throw new CoreValidationError("A migration is already registered for this source version.",[diagnostic("MIGRATION_DUPLICATE",`A migration from "${fromVersion}" is already registered.`,"$.schemaVersion")]);
    this.#migrations.set(fromVersion,{toVersion,migrate});return this;
  }
  migrate(project,targetVersion="0.1.0"){
    let current=clone(project);const visited=new Set();
    while(current.schemaVersion!==targetVersion){
      const from=current.schemaVersion;
      if(visited.has(from))throw new CoreValidationError("Migration cycle detected.",[diagnostic("MIGRATION_CYCLE",`Migration cycle at "${from}".`,"$.schemaVersion")]);
      visited.add(from);const migration=this.#migrations.get(from);
      if(!migration)throw new CoreValidationError("No migration path is registered.",[diagnostic("MIGRATION_UNSUPPORTED",`No migration from "${from}" to "${targetVersion}" is registered.`,"$.schemaVersion")]);
      current=migration.migrate(current);
      if(!current||current.schemaVersion!==migration.toVersion)throw new CoreValidationError("Migration returned an unexpected schema version.",[diagnostic("MIGRATION_RESULT_INVALID",`Expected schemaVersion "${migration.toVersion}".`,"$.schemaVersion")]);
    }
    return current;
  }
}
export function migrateProject(project,targetVersion="0.1.0",registry=new MigrationRegistry()){return registry.migrate(project,targetVersion);}
