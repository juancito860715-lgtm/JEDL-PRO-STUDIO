# Source dictionary snapshot

The authoritative input was the user's original `Diccionario_Semantico_Numerico_00-99.xlsx`, worksheet `SIGNIFICADOS`. Its 443 rows are transcribed row-for-row into `source.json`; original term cells are preserved without comma splitting or semantic inference. The JSON carries source filename, worksheet, extraction note and record count.

The engine can also load the original XLSX directly with `openpyxl==3.1.5`. CI runs against the checked-in snapshot to make integration tests reproducible and independent of manual uploads. Categories and synonym groups are intentionally unfilled until reviewed and curated.
