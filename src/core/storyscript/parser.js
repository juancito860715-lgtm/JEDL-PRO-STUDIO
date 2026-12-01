import { CoreValidationError, diagnostic, throwIfDiagnostics } from "../diagnostics.js";
import { validateStoryScript } from "./semantic-validator.js";
export function parseStoryScript(input) {
  let project;
  try {
    if(typeof input==="string") project=JSON.parse(input);
    else if(input&&typeof input==="object") project=JSON.parse(JSON.stringify(input));
    else throw new TypeError("StoryScript input must be a JSON string or plain JSON object.");
  } catch(error) {
    if(error instanceof SyntaxError||error instanceof TypeError) throw new CoreValidationError("StoryScript could not be parsed.",[diagnostic("JSON_PARSE_ERROR",error.message,"$")]);
    throw error;
  }
  throwIfDiagnostics(validateStoryScript(project),"StoryScript semantic validation failed.");
  return project;
}
