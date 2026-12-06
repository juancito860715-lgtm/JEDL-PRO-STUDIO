from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any, Callable

from .engine import SemanticEngine, normalize


@dataclass(frozen=True)
class Skill:
    """Public contract for one executable semantic skill."""

    id: str
    name: str
    description: str
    required_inputs: tuple[str, ...]


class SkillRuntime:
    """Validated dispatcher exposing semantic-engine capabilities as callable skills."""

    def __init__(self, engine: SemanticEngine):
        self.engine = engine
        self._handlers: dict[str, tuple[Skill, Callable[[dict[str, Any]], Any]]] = {}
        self._register_defaults()

    def _register(
        self,
        skill_id: str,
        name: str,
        description: str,
        required_inputs: tuple[str, ...],
        handler: Callable[[dict[str, Any]], Any],
    ) -> None:
        if skill_id in self._handlers:
            raise ValueError(f"duplicate skill id: {skill_id}")
        self._handlers[skill_id] = (
            Skill(skill_id, name, description, required_inputs),
            handler,
        )

    @staticmethod
    def _required(payload: dict[str, Any], keys: tuple[str, ...]) -> None:
        missing = [key for key in keys if key not in payload]
        if missing:
            raise ValueError("missing required input(s): " + ", ".join(missing))

    @staticmethod
    def _number(value: Any) -> str:
        raw = str(value).strip()
        number = raw.zfill(2)
        if not raw.isdigit() or len(number) != 2 or not 0 <= int(number) <= 99:
            raise ValueError("number must be between 00 and 99 using one or two digits")
        return number

    def _register_defaults(self) -> None:
        self._register("SK01", "Consulta de diccionario", "Devuelve todos los significados registrados para un número.", ("number",), lambda p: self.engine.meanings(self._number(p["number"])))
        self._register("SK02", "Extracción íntegra", "Devuelve las entradas fuente sin dividir celdas ni inferir términos.", (), lambda p: self.engine.extract())
        self._register("SK03", "Normalización lingüística", "Normaliza Unicode, mayúsculas, tildes y espacios.", ("text",), lambda p: self.engine.normalize_term(str(p["text"])))
        self._register("SK04", "Resolución de sinónimos", "Resuelve únicamente sinónimos incluidos en grupos curados.", ("term",), lambda p: self.engine.canonical_synonym(str(p["term"])))
        self._register("SK05", "Polisemia exacta", "Encuentra términos normalizados compartidos por varios números.", (), lambda p: self.engine.polysemy())
        self._register("SK06", "Taxonomía curada", "Lista categorías presentes en los datos; no inventa clasificaciones.", (), lambda p: self.engine.classifications())
        self._register("SK07", "Relaciones con evidencia", "Lista relaciones exactas o sinónimos curados con su evidencia.", (), lambda p: list(self.engine.relations))
        self._register("SK08", "Exploración de grafo", "Devuelve vecinos o componente conexo de un número.", ("number",), self._graph)
        self._register("SK09", "Análisis de contexto literal", "Detecta entradas presentes literalmente en una frase normalizada.", ("text",), lambda p: self.engine.analyze_context(str(p["text"])))
        self._register("SK10", "Registro temporal", "Añade observaciones fechadas o consulta un intervalo; no predice.", ("action",), self._temporal)
        self._register("SK11", "Narrativa descriptiva", "Construye una descripción basada exclusivamente en significados registrados.", ("number",), lambda p: self.engine.narrative(self._number(p["number"])))
        self._register("SK12", "Auditoría del diccionario", "Calcula cobertura, IDs, categorías y polisemia.", (), lambda p: self.engine.audit())
        self._register("SK13", "Búsqueda de términos", "Busca términos exactos o parciales sin afirmar equivalencia semántica.", ("query",), self._search)
        self._register("SK14", "Comparación de números", "Compara significados compartidos por coincidencia exacta o sinónimo curado.", ("left", "right"), self._compare)
        self._register("SK15", "Explicación de relación", "Explica por qué dos números están conectados y muestra la evidencia.", ("left", "right"), self._explain_relation)
        self._register("SK16", "Consulta por lotes", "Ejecuta varias consultas de diccionario en una sola llamada.", ("numbers",), self._batch)

    def list_skills(self) -> list[dict[str, Any]]:
        return [asdict(skill) for skill, _ in self._handlers.values()]

    def execute(self, skill_id: str, payload: dict[str, Any] | None = None) -> Any:
        if payload is None:
            data = {}
        elif not isinstance(payload, dict):
            raise TypeError("payload must be a JSON object")
        else:
            data = payload
        if skill_id not in self._handlers:
            raise KeyError(f"unknown skill: {skill_id}")
        skill, handler = self._handlers[skill_id]
        self._required(data, skill.required_inputs)
        return handler(data)

    def _graph(self, payload: dict[str, Any]) -> dict[str, Any]:
        number = self._number(payload["number"])
        mode = payload.get("mode", "neighbors")
        if mode == "neighbors":
            return {"number": number, "neighbors": self.engine.neighbors(number)}
        if mode == "component":
            return {"number": number, "component": self.engine.connected_component(number)}
        raise ValueError("mode must be 'neighbors' or 'component'")

    def _temporal(self, payload: dict[str, Any]) -> list[dict[str, Any]] | dict[str, Any]:
        action = payload["action"]
        if action == "add":
            self._required(payload, ("date", "number", "note"))
            self.engine.add_observation(str(payload["date"]), self._number(payload["number"]), str(payload["note"]))
            return {"saved": True, "count": len(self.engine.observations)}
        if action == "list":
            self._required(payload, ("start", "end"))
            return self.engine.observations_between(str(payload["start"]), str(payload["end"]))
        raise ValueError("action must be 'add' or 'list'")

    def _search(self, payload: dict[str, Any]) -> list[dict[str, Any]]:
        query = normalize(str(payload["query"]))
        if not query:
            raise ValueError("query must contain searchable text")
        mode = payload.get("mode", "contains")
        if mode not in {"exact", "contains"}:
            raise ValueError("mode must be 'exact' or 'contains'")
        matches = []
        for entry in self.engine.entries:
            term = entry["normalized"]
            found = term == query if mode == "exact" else query in term
            if found:
                matches.append({
                    "number": entry["number"],
                    "id": entry.get("id", ""),
                    "term": entry["term"],
                    "match_type": "exact" if term == query else "substring",
                    "evidence": entry["term"],
                })
        return matches

    def _compare(self, payload: dict[str, Any]) -> dict[str, Any]:
        left, right = self._number(payload["left"]), self._number(payload["right"])
        left_entries, right_entries = self.engine.meanings(left), self.engine.meanings(right)
        right_terms = {entry["normalized"]: entry for entry in right_entries}
        shared = []
        for entry in left_entries:
            other = right_terms.get(entry["normalized"])
            if other:
                shared.append({"type": "exact_match", "left": entry["term"], "right": other["term"], "evidence": entry["normalized"]})
        left_synonyms = {}
        for entry in left_entries:
            canonical = self.engine.canonical_synonym(entry["term"])
            if canonical:
                left_synonyms[canonical] = entry
        for entry in right_entries:
            canonical = self.engine.canonical_synonym(entry["term"])
            if canonical and canonical in left_synonyms and not any(x["type"] == "exact_match" and x["left"] == left_synonyms[canonical]["term"] and x["right"] == entry["term"] for x in shared):
                shared.append({"type": "curated_synonym", "left": left_synonyms[canonical]["term"], "right": entry["term"], "evidence": canonical})
        return {"left": left, "right": right, "shared_meanings": shared, "relation_found": bool(shared)}

    def _explain_relation(self, payload: dict[str, Any]) -> dict[str, Any]:
        left, right = self._number(payload["left"]), self._number(payload["right"])
        evidence = [edge for edge in self.engine.relations if set(edge["numbers"]) == {left, right}]
        return {"left": left, "right": right, "connected": bool(evidence), "evidence": evidence}

    def _batch(self, payload: dict[str, Any]) -> list[dict[str, Any]]:
        numbers = payload["numbers"]
        if not isinstance(numbers, list):
            raise TypeError("numbers must be a JSON array")
        if len(numbers) > 100:
            raise ValueError("at most 100 numbers per batch")
        return [{"number": self._number(number), "meanings": self.engine.meanings(self._number(number))} for number in numbers]


# --- SKILLS AVANZADAS INYECTADAS AUTOMÁTICAMENTE ---
from . import advanced_skills

# Intentar registrar en el diccionario de skills del motor
try:
    # Si el motor usa un diccionario llamado SKILLS o SKILL_CATALOG
    if 'SKILLS' in globals():
        SKILLS.update({
            "SK17": advanced_skills.sk17_prospective_reconstruction,
            "SK18": advanced_skills.sk18_paradigmatic_expansion,
            "SK19": advanced_skills.sk19_syntagmatic_bridge,
            "SK20": advanced_skills.sk20_narrative_coherence_checker,
            "SK21": advanced_skills.sk21_semantic_density
        })
    elif 'SKILL_CATALOG' in globals():
        # Si usa otra estructura, se añade aquí
        for skill_id, func in [
            ("SK17", advanced_skills.sk17_prospective_reconstruction),
            ("SK18", advanced_skills.sk18_paradigmatic_expansion),
            ("SK19", advanced_skills.sk19_syntagmatic_bridge),
            ("SK20", advanced_skills.sk20_narrative_coherence_checker),
            ("SK21", advanced_skills.sk21_semantic_density)
        ]:
            if isinstance(SKILL_CATALOG, list):
                SKILL_CATALOG.append({"id": skill_id, "function": func})
            elif isinstance(SKILL_CATALOG, dict):
                SKILL_CATALOG[skill_id] = func
except Exception as e:
    print(f"Advertencia al registrar: {e}")
