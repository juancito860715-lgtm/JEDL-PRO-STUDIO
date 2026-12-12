# Fase 14 — Validación semántica y documental

Esta fase añade una auditoría acumulativa sobre el artefacto v1.5 y el manifiesto `data/semantic-dictionary/curation.json`.

## Reglas de interpretación
- Una categoría curatorial es una asignación documental, no una relación semántica demostrada.
- Un excerpt no genérico se clasifica como pendiente de verificación; no se acepta como prueba hasta comprobar su fuente primaria.
- Los términos repetidos se preservan como entradas independientes hasta revisar contexto.
- Las expresiones multipalabra se auditan sin descomponer automáticamente su significado.
- No se calcula acuerdo entre anotadores sin una segunda revisión independiente y ciega.
- No se incorporan predicciones, rankings, causalidad ni recomendaciones.

## Ejecución
El workflow descarga el artefacto v1.5 verificado (run 48902636526), calcula v1.6 en GitHub Actions y publica `v1_6.json` más `manifest-v1_6.json` como artefacto de 90 días. El manifiesto incluye SHA-256 del archivo completo y del payload sin la sección `integrity`.
