import { CoreValidationError, diagnostic } from "../diagnostics.js";
import { parseStoryScript } from "../storyscript/parser.js";
import { migrateProject, MigrationRegistry } from "./migrations.js";
const clone=(v)=>JSON.parse(JSON.stringify(v));
export class MemoryProjectRepository{
  #records=new Map();
  async create(record){if(this.#records.has(record.id))throw new CoreValidationError("Project already exists.",[diagnostic("PROJECT_ALREADY_EXISTS",`Project "${record.id}" already exists.`,"$.project.id")]);this.#records.set(record.id,clone(record));return clone(record);}
  async get(id){const r=this.#records.get(id);return r?clone(r):null;}
  async update(id,record,expectedRevision){const current=this.#records.get(id);if(!current)throw new CoreValidationError("Project was not found.",[diagnostic("PROJECT_NOT_FOUND",`Project "${id}" was not found.`,"$.project.id")]);if(current.revision!==expectedRevision)throw new CoreValidationError("Project revision conflict.",[diagnostic("PROJECT_REVISION_CONFLICT",`Expected revision ${expectedRevision}, current revision is ${current.revision}.`,"$.revision",{expectedRevision,currentRevision:current.revision})]);this.#records.set(id,clone(record));return clone(record);}
  async list(){return [...this.#records.values()].map(({id,revision,schemaVersion,project})=>({id,name:project.project.name,revision,schemaVersion})).sort((a,b)=>a.id<b.id?-1:a.id>b.id?1:0);}
}
export class ProjectStore{
  constructor(repository=new MemoryProjectRepository(),migrationRegistry=new MigrationRegistry()){
    if(!repository||typeof repository.create!=="function"||typeof repository.get!=="function"||typeof repository.update!=="function")throw new TypeError("Project repository must implement create, get and update.");
    this.repository=repository;this.migrationRegistry=migrationRegistry;
  }
  async create(input){const project=parseStoryScript(input);return this.repository.create({id:project.project.id,revision:1,schemaVersion:project.schemaVersion,project});}
  async open(id,{targetVersion="0.1.0"}={}){const record=await this.repository.get(id);if(!record)throw new CoreValidationError("Project was not found.",[diagnostic("PROJECT_NOT_FOUND",`Project "${id}" was not found.`,"$.project.id")]);const project=migrateProject(record.project,targetVersion,this.migrationRegistry);return {...record,project};}
  async save(id,input,expectedRevision){const project=parseStoryScript(input);if(project.project.id!==id)throw new CoreValidationError("Project ID cannot change during save.",[diagnostic("PROJECT_ID_IMMUTABLE",`Cannot save project "${project.project.id}" under ID "${id}".`,"$.project.id")]);if(!Number.isSafeInteger(expectedRevision)||expectedRevision<1)throw new RangeError("expectedRevision must be a positive safe integer.");const current=await this.repository.get(id);if(!current)throw new CoreValidationError("Project was not found.",[diagnostic("PROJECT_NOT_FOUND",`Project "${id}" was not found.`,"$.project.id")]);const next={id,revision:current.revision+1,schemaVersion:project.schemaVersion,project};return this.repository.update(id,next,expectedRevision);}
  list(){return this.repository.list();}
}
