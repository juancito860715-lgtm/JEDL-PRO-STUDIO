#!/usr/bin/env python3
"""Validate the canonical H-SC historical source without changing its order."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

EXPECTED_SHA256 = "2a6ece70aec8a9ecc7ebf3476e5af68a5f1b51596fe964b350a2c9ffeabff60f"
EXPECTED_OCCURRENCES = 5228
EXPECTED_MONTH_GROUPS = 172
MONTHS = (
    "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
    "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
)
MONTH_INDEX = {name: index + 1 for index, name in enumerate(MONTHS)}
DEFAULT_SOURCE = Path("data/historical/Registro_historico_5228.txt")


def parse_history(text: str) -> list[dict]:
    records: list[dict] = []
    current_year: int | None = None
    previous_key: tuple[int, int] | None = None

    for line_number, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line:
            continue

        year_match = re.fullmatch(r"(\d{4}):?", line)
        if year_match:
            year = int(year_match.group(1))
            if current_year is not None and year <= current_year:
                raise ValueError(f"El año no avanza en línea {line_number}: {line}")
            current_year = year
            continue

        month_match = re.fullmatch(r"([A-Za-zÁÉÍÓÚáéíóúÑñ]+):\s*(.*)", line)
        if not month_match:
            raise ValueError(f"Línea sin estructura año/mes en línea {line_number}: {line}")

        if current_year is None:
            raise ValueError(f"Mes sin año precedente en línea {line_number}")

        month_name, payload = month_match.groups()
        if month_name not in MONTH_INDEX:
            raise ValueError(f"Mes no reconocido en línea {line_number}: {month_name}")

        key = (current_year, MONTH_INDEX[month_name])
        if previous_key is not None and key <= previous_key:
            raise ValueError(f"El orden año-mes no es estrictamente creciente en línea {line_number}")

        tokens = payload.split()
        if not tokens:
            raise ValueError(f"Mes sin apariciones en línea {line_number}")
        if any(re.fullmatch(r"\d{2}", token) is None for token in tokens):
            raise ValueError(f"Valor que no conserva dos dígitos en línea {line_number}")

        records.append({
            "year": current_year,
            "month": month_name,
            "month_index": MONTH_INDEX[month_name],
            "values": tokens,
            "line": line_number,
        })
        previous_key = key

    return records


def expected_month_keys() -> list[tuple[int, int]]:
    keys = []
    year, month = 2012, 1
    while (year, month) <= (2026, 4):
        keys.append((year, month))
        month += 1
        if month == 13:
            year += 1
            month = 1
    return keys


def validate_source(path: Path) -> dict:
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"SHA-256 incorrecto: {digest}")

    text = raw.decode("utf-8")
    records = parse_history(text)
    keys = [(r["year"], r["month_index"]) for r in records]
    values = [value for record in records for value in record["values"]]

    if keys != expected_month_keys():
        raise ValueError("La secuencia de grupos año-mes no coincide con 2012-01..2026-04")
    if len(records) != EXPECTED_MONTH_GROUPS:
        raise ValueError(f"Grupos año-mes incorrectos: {len(records)}")
    if len(values) != EXPECTED_OCCURRENCES:
        raise ValueError(f"Apariciones incorrectas: {len(values)}")
    if set(values) != {f"{number:02d}" for number in range(100)}:
        raise ValueError("El dominio observado no contiene exactamente 00–99")

    yearly_counts: dict[str, int] = {}
    for record in records:
        key = str(record["year"])
        yearly_counts[key] = yearly_counts.get(key, 0) + len(record["values"])

    return {
        "source": str(path),
        "sha256": digest,
        "occurrences": len(values),
        "year_month_groups": len(records),
        "first_year_month": f"{records[0]['year']}-{records[0]['month_index']:02d}",
        "last_year_month": f"{records[-1]['year']}-{records[-1]['month_index']:02d}",
        "distinct_values": len(set(values)),
        "yearly_occurrences": yearly_counts,
        "order_and_duplicates_preserved": True,
        "daily_dates_inferred": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_SOURCE)
    args = parser.parse_args()
    result = validate_source(args.input)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
