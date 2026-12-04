# Motor semántico y runtime de skills 00–99

El motor expone un runtime ejecutable con 16 skills identificadas (SK01–SK16). Cada skill tiene un contrato de entrada, validación, función y salida. El runtime se invoca desde Python mediante `SkillRuntime(engine).execute("SK13", {"query": "soldado"})` y se enumera con `list_skills()`.

| ID | Skill | Comportamiento |
|---|---|---|
| SK01 | Consulta de diccionario | Significados por número |
| SK02 | Extracción íntegra | Entradas de origen preservadas |
| SK03 | Normalización lingüística | Unicode, tildes, mayúsculas y espacios |
| SK04 | Resolución de sinónimos | Solo grupos curados |
| SK05 | Polisemia exacta | Términos compartidos |
| SK06 | Taxonomía curada | Categorías realmente registradas |
| SK07 | Relaciones con evidencia | Coincidencias exactas/sinónimos curados |
| SK08 | Exploración de grafo | Vecinos y componentes |
| SK09 | Análisis de contexto literal | Presencia textual, no inferencia |
| SK10 | Registro temporal | Añadir y consultar observaciones |
| SK11 | Narrativa descriptiva | Texto trazable a entradas |
| SK12 | Auditoría | Integridad y cobertura |
| SK13 | Búsqueda de términos | Coincidencia exacta o parcial |
| SK14 | Comparación de números | Significados compartidos |
| SK15 | Explicación de relación | Evidencia entre dos números |
| SK16 | Consulta por lotes | Varias consultas de una vez |

## Ejemplo

```python
from semantic_engine import SemanticEngine, SkillRuntime

engine = SemanticEngine.from_json("data/semantic-dictionary/source.json")
skills = SkillRuntime(engine)
print(skills.execute("SK01", {"number": "04"}))
print(skills.execute("SK13", {"query": "soldado"}))
print(skills.execute("SK15", {"left": "04", "right": "51"}))
```

## Límites de los datos actuales

La implementación es funcional, pero no equivale a conocimiento semántico completo. El snapshot contiene 443 entradas de origen y actualmente las 443 categorías están vacías. No hay grupos de sinónimos curados en el snapshot. Por eso SK04 solo resolverá sinónimos cuando se inyecte un catálogo validado; SK06 devolverá categorías vacías; y SK07/SK14/SK15 no deben presentar coincidencias textuales como relaciones conceptuales. SK13 es búsqueda léxica, no comprensión de lenguaje natural.

Las categorías, sinonimias, hiperónimos, hipónimos y relaciones conceptuales deben incorporarse mediante datos curados con procedencia y revisión, no generarse como hechos automáticamente. El sistema no realiza predicciones ni recomienda apuestas.

## Persistencia de observaciones (SK10)

La persistencia es opcional y se activa pasando `observations_path` al constructor o a `from_json`/`from_excel`. El archivo usa JSON versionado (`schema_version: 1`) y se escribe de forma atómica mediante un archivo temporal y reemplazo. Si no se configura una ruta, el comportamiento permanece en memoria como antes. Al cargar, se valida el contrato, el formato ISO `YYYY-MM-DD`, el número `00–99` y el tipo de la nota. No se guardan automáticamente datos externos ni el histórico original.

```python
engine = SemanticEngine.from_json(
    "data/semantic-dictionary/source.json",
    observations_path="var/observations.json",
)
```

## Validación del runtime

Un payload omitido (`None`) se trata como objeto vacío para permitir skills sin entradas. Cualquier payload explícito que no sea un objeto JSON/Python (`dict`) se rechaza, incluso si es falso/vacío, como `[]` o `""`.

## Pruebas

`python -m unittest discover -s tests -p "test_skill_runtime.py" -v`
