# H-SC — Canonicalización y validación del registro histórico

**Versión:** 0.1.0  
**Fecha:** 2026-12-15  
**Estado:** fuente histórica canónica identificada, verificada y protegida mediante validación automatizada.  
**Archivo activo:** `data/historical/Registro_historico_5228.txt`.

## 1. Fuente canónica

| Propiedad | Valor verificado |
|---|---|
| Archivo original | `Registro histórico.json.txt` |
| Archivo en repositorio | `data/historical/Registro_historico_5228.txt` |
| SHA-256 del contenido | `2a6ece70aec8a9ecc7ebf3476e5af68a5f1b51596fe964b350a2c9ffeabff60f` |
| Tamaño | 17.194 bytes |
| Apariciones | 5.228 |
| Grupos año-mes | 172 |
| Cobertura temporal | enero de 2012 a abril de 2026 |
| Organización | año → mes → secuencia ordenada de números |

La identidad del archivo fue comprobada calculando SHA-256 sobre sus bytes originales. El contenido se incorporó al repositorio sin reordenar valores, eliminar duplicados, completar huecos ni asignar fechas individuales.

## 2. Auditoría del registro anterior de 4.018

El archivo de Library `historico.json` tenía 4.018 valores y SHA-256 `55d941a8ec921abe916362684ef90cce0e6e5183a6c96a68019f73f10cf14a6c`.

La comparación secuencial confirmó que esos 4.018 valores son exactamente el prefijo inicial del registro de 5.228. Por tanto, el archivo anterior omitía las últimas 1.210 apariciones del registro completo.

**Decisión:** `historico.json` fue retirado de la Biblioteca activa y enviado a la papelera el 2026-12-15. No es una fuente válida para análisis posteriores. Los informes históricos que mencionan 4.018 se conservan como documentos de auditoría de aquella versión, pero sus cifras no deben reutilizarse como resultados del corpus completo.

## 3. Reglas de integridad

El validador automatizado exige:

1. SHA-256 exacto del archivo canónico.
2. Exactamente 5.228 apariciones.
3. Exactamente 172 grupos año-mes consecutivos desde 2012-01 hasta 2026-04.
4. Cada valor conserva dos dígitos, incluidos ceros iniciales.
5. Todos los valores pertenecen al dominio 00–99.
6. Se conserva el orden original y la multiplicidad de las apariciones.
7. Cada línea de mes se asocia al año que la precede; no se crean fechas diarias.
8. Cualquier discrepancia de contenido, cantidad, formato o secuencia detiene la validación.

Implementación:
- `scripts/hsc/validate_historical_source.py`
- `tests/hsc/test_historical_source.py`
- `.github/workflows/hsc-historical-source.yml`

## 4. Resultados de la verificación inicial

- SHA-256 calculado sobre el archivo original: coincide.
- Apariciones parseadas: 5.228.
- Grupos año-mes parseados: 172.
- Primer grupo: 2012-01.
- Último grupo: 2026-04.
- Valores distintos: 100.
- Dominio observado: 00–99.
- Líneas no vacías sin estructura válida: 0.
- Archivo de 4.018: prefijo exacto, no histórico completo.

## 5. Uso en análisis posteriores

Toda ejecución temporal H-SC debe leer exclusivamente `data/historical/Registro_historico_5228.txt` y superar el validador antes de calcular estadísticas. Los resultados anteriores basados en el vector de 4.018 no se combinan con los resultados del registro completo.

El archivo conserva secuencias y contexto mensual; no proporciona fechas individuales dentro de cada mes. Ningún análisis debe inventar esas fechas ni interpolar apariciones.

## 6. Trazabilidad

- Fuente original: SHA-256 `2a6ece70aec8a9ecc7ebf3476e5af68a5f1b51596fe964b350a2c9ffeabff60f`.
- Registro de 4.018 retirado: SHA-256 `55d941a8ec921abe916362684ef90cce0e6e5183a6c96a68019f73f10cf14a6c`.
- El diccionario `source.json` y la curaduría `curation.json` no se modificaron.
