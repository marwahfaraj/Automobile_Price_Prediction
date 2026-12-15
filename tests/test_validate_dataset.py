import csv
from pathlib import Path
import tempfile
import unittest

from scripts.validate_dataset import DEFAULT_DATASET, validate_dataset

HEADER = [f"feature_{index}" for index in range(25)] + ["price"]
FEATURES = ["sample"] * 25


class DatasetValidationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "automobiles.csv"

    def write_rows(self, *rows):
        with self.path.open("w", encoding="utf-8", newline="") as stream:
            csv.writer(stream).writerows(rows)

    def test_checked_in_dataset(self):
        self.assertEqual(validate_dataset(DEFAULT_DATASET), (205, 4))

    def test_known_missing_marker(self):
        self.write_rows(HEADER, FEATURES + ["1000"], FEATURES + ["?"])
        self.assertEqual(validate_dataset(self.path), (2, 1))

    def test_missing_price_column(self):
        self.write_rows(HEADER[:-1] + ["cost"])
        with self.assertRaisesRegex(ValueError, "including price"):
            validate_dataset(self.path)

    def test_short_record(self):
        self.write_rows(HEADER, FEATURES)
        with self.assertRaisesRegex(ValueError, "Line 2: expected 26 fields"):
            validate_dataset(self.path)

    def test_invalid_price_values(self):
        for price in ("unknown", "", "NaN", "inf", "-10", "0"):
            with self.subTest(price=price):
                self.write_rows(HEADER, FEATURES + [price])
                with self.assertRaisesRegex(ValueError, "Line 2"):
                    validate_dataset(self.path)

    def test_no_usable_price(self):
        self.write_rows(HEADER, FEATURES + ["?"])
        with self.assertRaisesRegex(ValueError, "at least one usable price"):
            validate_dataset(self.path)
