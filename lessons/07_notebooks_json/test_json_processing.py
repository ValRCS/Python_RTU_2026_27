"""No repozitorija saknes: python -m unittest discover -s lessons/07_notebooks_json -p "test_*.py" """
import csv
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "live_coding"))
from json_workflow import filter_expenses, category_totals

ROOT = Path(__file__).resolve().parents[2]

class JsonProcessingTests(unittest.TestCase):
    def setUp(self):
        with (ROOT / "datasets" / "expenses.json").open(encoding="utf-8") as file:
            self.expenses = json.load(file)

    def test_csv_json_consistency(self):
        with (ROOT / "datasets" / "expenses.csv").open(encoding="utf-8", newline="") as file:
            rows = list(csv.DictReader(file))
        for row in rows:
            row["amount_eur"] = float(row["amount_eur"])
        self.assertEqual(rows, self.expenses)
        self.assertEqual(len(rows), 10)
        self.assertAlmostEqual(sum(row["amount_eur"] for row in rows), 35.0)

    def test_round_trip(self):
        self.assertEqual(json.loads(json.dumps(self.expenses)), self.expenses)

    def test_filter(self):
        food = filter_expenses(self.expenses, "food")
        self.assertEqual(len(food), 5)
        self.assertAlmostEqual(sum(row["amount_eur"] for row in food), 13.50)
        self.assertEqual(filter_expenses(self.expenses, "unknown"), [])

    def test_totals(self):
        totals = category_totals(self.expenses)
        self.assertEqual(set(totals), {"food", "transport", "books", "household"})
        for category, expected in {"food": 13.50, "transport": 3.00, "books": 15.60, "household": 2.90}.items():
            self.assertAlmostEqual(totals[category], expected)
        self.assertAlmostEqual(sum(totals.values()), 35.00)
        self.assertEqual(category_totals([]), {})

    def test_invalid_json(self):
        with self.assertRaises(json.JSONDecodeError):
            json.loads('{"city": "Rīga",}')

    def test_nonserializable_set(self):
        with self.assertRaises(TypeError):
            json.dumps({"Rīga", "Cēsis"})

if __name__ == "__main__":
    unittest.main()
