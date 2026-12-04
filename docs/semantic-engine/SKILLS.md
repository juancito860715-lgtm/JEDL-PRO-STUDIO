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

## Límites de los datos actuales

El snapshot conserva 443 entradas de origen. Las 443 categorías están vacías y no hay grupos de sinónimos curados en ese snapshot. Por eso SK04 solo resolverá sinónimos cuando se inyecte un catálogo validado; SK06 devolverá categorías vacías; y las coincidencias textuales no deben presentarse como relaciones conceptuales. SK13 es búsqueda léxica, no comprensión de lenguaje natural.

Las categorías, sinonimias, hiperónimos, hipónimos y relaciones conceptuales se incorporan mediante datos curados con procedencia y revisión, no se generan como hechos automáticamente. El sistema no realiza predicciones ni recomienda apuestas.

## Catálogo de curación con procedencia

`data/semantic-dictionary/curation.json` es un manifiesto separado del snapshot fuente. Se inicializa deliberadamente con tres colecciones vacías: `categories`, `synonym_groups` y `relations`. No se rellenan automáticamente las 443 categorías ni se altera `source.json`.

Cada anotación debe tener:
- Un ID de registro único.
- Referencia a una entrada fuente válida cuando corresponda.
- Estado `approved`, identidad de revisor y fecha ISO `YYYY-MM-DD`.
- Evidencia trazable: tipo de fuente (`primary` o `reference`), nombre, localizador y extracto.
- Para relaciones, un predicado de una lista permitida y dos IDs fuente distintos.
- Para sinónimos, términos normalizados no ambiguos y sin pertenecer a dos grupos.

El auditor rechaza IDs desconocidos, duplicados, registros sin revisión/evidencia, fechas no canónicas, sinónimos solapados y predicados no permitidos. No decide si una afirmación es verdadera por sí mismo: verifica que cada afirmación esté documentada y revisada. La calidad sustantiva de la evidencia requiere revisión humana.

Cuando se proporciona `curation_path` a `SemanticEngine.from_json`, el motor valida el manifiesto antes de cargarlo y aplica las categorías, grupos de sinónimos y relaciones aprobadas al runtime. SK04, SK06, SK07, SK08 y SK15 consumen esas anotaciones; SK07 conserva extracto y procedencia de las relaciones curadas. El snapshot fuente permanece intacto. El CLI acepta `--curation` junto con `--source-json`. Las métricas de auditoría distinguen categorías aplicadas, términos de sinónimos curados y relaciones curadas.

Ejecutar:

```bash
python scripts/audit_semantic_curation.py
python -m unittest discover -s tests -p "test_semantic_curation.py" -v
```

El informe distingue asignaciones aprobadas, entradas aún sin categoría, grupos de sinónimos y relaciones. Con el manifiesto inicial, el resultado esperado es 0 anotaciones aprobadas y 443 entradas sin categoría; esto es un estado pendiente, no un error ni una clasificación inferida.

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

```bash
python -m unittest discover -s tests -p "test_skill_runtime.py" -v
python -m unittest discover -s tests -p "test_semantic_curation.py" -v
```
