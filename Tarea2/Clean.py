from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path
from urllib.parse import urlparse


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_INPUT = BASE_DIR / "data.csv"
DEFAULT_OUTPUT = BASE_DIR / "data_clean.csv"

LENGTH_RE = re.compile(r"^(?P<value>\d+(?:\.\d+)?)\s*m$", re.IGNORECASE)
AGE_RE = re.compile(
    r"^(?P<stage>.*?)(?:\s+(?P<older>\d+(?:\.\d+)?)"
    r"(?:-(?P<younger>\d+(?:\.\d+)?))?\s+million years ago)?$",
    re.IGNORECASE,
)
GEOLOGIC_PREFIXES = ("Early ", "Mid ", "Late ")

OUTPUT_COLUMNS = [
    "name",
    "species",
    "scientific_name",
    "diet",
    "type",
    "lived_in",
    "length_m",
    "period",
    "period_stage",
    "max_age_mya",
    "min_age_mya",
    "taxonomy",
    "named_by",
    "link",
]


def normalize_text(value: str | None) -> str:
    """Trim text and collapse tabs/newlines/repeated spaces."""
    return re.sub(r"\s+", " ", value or "").strip()


def format_number(value: float) -> str:
    """Write compact, spreadsheet-friendly numeric values."""
    return f"{value:g}"


def parse_length(value: str) -> str:
    """Convert values such as '8.0m' to numeric metres."""
    if not value:
        return ""
    match = LENGTH_RE.fullmatch(value)
    return format_number(float(match.group("value"))) if match else ""


def parse_period(value: str) -> tuple[str, str, str]:
    """Return geologic stage, maximum age and minimum age in MYA."""
    if not value:
        return "", "", ""

    match = AGE_RE.fullmatch(value)
    if not match:
        return value, "", ""

    stage = normalize_text(match.group("stage"))
    older = match.group("older")
    younger = match.group("younger") or older
    if not older:
        return stage, "", ""

    return stage, format_number(float(older)), format_number(float(younger))


def is_valid_url(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def clean_row(raw_row: dict[str, str], repairs: dict[str, int]) -> dict[str, str]:
    row = {key: normalize_text(value) for key, value in raw_row.items()}

    # Repair a misplaced country: Hagryphus has USA in period and no lived_in.
    if row["period"] and not row["period"].startswith(GEOLOGIC_PREFIXES) and not row["lived_in"]:
        row["lived_in"] = row["period"]
        row["period"] = ""
        repairs["misplaced_country"] += 1

    # Repair a misplaced length: Lesothosaurus has 1.0m in type.
    if LENGTH_RE.fullmatch(row["type"]) and not row["length"]:
        row["length"] = row["type"]
        row["type"] = ""
        repairs["misplaced_length"] += 1

    stage, max_age, min_age = parse_period(row["period"])
    length_m = parse_length(row["length"])
    if row["length"] and not length_m:
        repairs["invalid_length_removed"] += 1

    name = row["name"].lower()
    species = row["species"].lower()
    scientific_name = " ".join(part for part in (name.capitalize(), species) if part)

    link = row["link"] if is_valid_url(row["link"]) else ""
    if row["link"] and not link:
        repairs["invalid_url_removed"] += 1

    return {
        "name": name,
        "species": species,
        "scientific_name": scientific_name,
        "diet": row["diet"].lower(),
        "type": row["type"].lower(),
        "lived_in": row["lived_in"],
        "length_m": length_m,
        "period": row["period"],
        "period_stage": stage,
        "max_age_mya": max_age,
        "min_age_mya": min_age,
        "taxonomy": row["taxonomy"],
        "named_by": row["named_by"],
        "link": link,
    }


def clean_csv(input_path: Path, output_path: Path) -> None:
    if not input_path.is_file():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    repairs = {
        "misplaced_country": 0,
        "misplaced_length": 0,
        "invalid_length_removed": 0,
        "invalid_url_removed": 0,
    }

    with input_path.open("r", encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        missing = set((reader.fieldnames or [])) ^ {
            "name", "diet", "period", "lived_in", "type", "length",
            "taxonomy", "named_by", "species", "link",
        }
        if missing:
            raise ValueError(f"Unexpected CSV columns: {sorted(missing)}")
        cleaned_rows = [clean_row(row, repairs) for row in reader]

    # Remove exact duplicates after normalization while preserving source order.
    unique_rows: list[dict[str, str]] = []
    seen: set[tuple[str, ...]] = set()
    for row in cleaned_rows:
        signature = tuple(row[column] for column in OUTPUT_COLUMNS)
        if signature not in seen:
            seen.add(signature)
            unique_rows.append(row)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        writer.writerows(unique_rows)

    print(f"Input: {input_path}")
    print(f"Output: {output_path}")
    print(f"Rows read: {len(cleaned_rows)}")
    print(f"Rows written: {len(unique_rows)}")
    print(f"Duplicates removed: {len(cleaned_rows) - len(unique_rows)}")
    print(f"Misplaced countries repaired: {repairs['misplaced_country']}")
    print(f"Misplaced lengths repaired: {repairs['misplaced_length']}")
    print(f"Missing lengths retained: {sum(not row['length_m'] for row in unique_rows)}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("output", nargs="?", type=Path, default=DEFAULT_OUTPUT)
    return parser.parse_args()


if __name__ == "__main__":
    arguments = parse_args()
    clean_csv(arguments.input.resolve(), arguments.output.resolve())
