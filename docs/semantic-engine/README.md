# Motor semántico Python 00-99

Migración de las 12 capacidades anteriores de VBA a un paquete Python determinista.

- Diccionario: lectura de hoja SIGNIFICADOS del XLSX.
- Extracción: conserva cada celda como unidad; no divide por comas.
- Normalización: Unicode, tildes, mayúsculas y espacios.
- Sinónimos: solo grupos explícitamente curados.
- Polisemia: términos normalizados compartidos entre números.
- Clasificación: solo categorías presentes en el libro.
- Relaciones: aristas con tipo y evidencia.
- Grafo: 100 nodos, vecinos y componentes conexos.
- Contexto: coincidencias literales normalizadas.
- Temporal: observaciones fechadas, sin predicción.
- Narrativa: descripción de significados registrados.
- Validación: cobertura, IDs, categorías y duplicados.

Instalación: python -m pip install openpyxl==3.1.5
Pruebas: python -m unittest discover -s tests -v
Auditoría: python scripts/run_semantic_engine.py --workbook Diccionario_Semantico_Numerico_00-99.xlsx

GitHub Actions ejecuta pruebas unitarias en PR. Para validar el Excel original, lanzar manualmente el workflow y proporcionar el XLSX codificado en base64 como input. El archivo solo existe en el runner efímero; no se agrega al repositorio.

No se inventan sinónimos ni categorías. Las coincidencias literales no se presentan como equivalencias semánticas.
