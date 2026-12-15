"""Check the shape and price values of the bundled automobile dataset."""

import argparse
import csv
import math
from pathlib import Path

DEFAULT_DATASET = Path(__file__).resolve().parents[1] / "data" / "Automobile_data.csv"


def validate_dataset(path: Path) -> tuple[int, int]:
    """Return the number of records and missing prices after validation."""
    records = missing_prices = 0
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        header = next(reader, [])
        if len(header) != 26 or len(set(header)) != 26 or "price" not in header:
            raise ValueError("Expected 26 unique columns including price.")
        price_index = header.index("price")
        for row in reader:
            if len(row) != len(header):
                raise ValueError(f"Line {reader.line_num}: expected {len(header)} fields.")
            records += 1
            price = row[price_index]
            if price == "?":
                missing_prices += 1
                continue
            try:
                value = float(price)
            except ValueError as error:
                raise ValueError(f"Line {reader.line_num}: invalid price {price!r}.") from error
            if not math.isfinite(value) or value <= 0:
                raise ValueError(f"Line {reader.line_num}: price must be finite and positive.")

    if records == missing_prices:
        raise ValueError("Expected at least one usable price.")
    return records, missing_prices


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, nargs="?", default=DEFAULT_DATASET)
    args = parser.parse_args()
    try:
        records, missing = validate_dataset(args.path)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"{args.path}: {error}\n")
    print(f"Validated {records} records ({missing} missing prices).")


if __name__ == "__main__":
    main()
