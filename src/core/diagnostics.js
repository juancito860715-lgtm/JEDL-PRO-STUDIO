export function diagnostic(code, message, path = "$", details = {}) {
  return Object.freeze({ code, message, path, severity: "error", ...details });
}
export class CoreValidationError extends Error {
  constructor(message, diagnostics = []) {
    super(message); this.name = "CoreValidationError"; this.diagnostics = Object.freeze([...diagnostics]);
  }
}
export function throwIfDiagnostics(diagnostics, message = "Project validation failed") {
  if (diagnostics.length > 0) throw new CoreValidationError(message, diagnostics);
}
