import csv
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, Mock

from api_tools import (load_sample, valid_recipes, find_ingredient,
                       ingredient_counts, export_recipes, weather_pairs, get_json)


class ApiProcessingTests(unittest.TestCase):
    def setUp(self):
        self.rows = valid_recipes(load_sample("api_recipes_sample.json"))

    def test_filter(self):
        self.assertEqual(len(self.rows), 6)
        self.assertEqual(len(find_ingredient(self.rows, "POTATO")), 3)
        self.assertEqual(find_ingredient(self.rows, ""), [])

    def test_stats(self):
        self.assertEqual(ingredient_counts(self.rows).most_common(1), [("salt", 4)])
        self.assertAlmostEqual(sum(r["cookTimeMinutes"] for r in self.rows) / 6, 125 / 6)

    def test_validation(self):
        with self.assertRaises(ValueError):
            valid_recipes([])
        self.assertEqual(valid_recipes({"recipes": [None, {}, {"name": "x"}]}), [])
        invalid = dict(self.rows[0], rating=float("nan"))
        self.assertEqual(valid_recipes({"recipes": [invalid]}), [])

    def test_export(self):
        with tempfile.TemporaryDirectory() as folder:
            export_recipes(self.rows[:2], folder)
            with (Path(folder) / "selected_recipes.json").open(encoding="utf-8") as file:
                self.assertEqual(json.load(file), self.rows[:2])
            with (Path(folder) / "selected_recipes.csv").open(encoding="utf-8", newline="") as file:
                self.assertEqual(len(list(csv.DictReader(file))), 2)

    def test_weather(self):
        pairs = weather_pairs(load_sample("api_weather_sample.json"))
        self.assertEqual([v for _, v in pairs], [-2, 0, 2, 4])
        with self.assertRaises(ValueError):
            weather_pairs({"hourly": {"time": ["a"], "temperature_2m": []}})

    @patch("requests.get")
    def test_get_json(self, get):
        response = Mock()
        response.json.return_value = {"ok": True}
        get.return_value = response
        self.assertEqual(get_json("https://example.com", {"limit": 1}), {"ok": True})
        get.assert_called_once_with("https://example.com", params={"limit": 1}, timeout=10)
        response.raise_for_status.assert_called_once()


if __name__ == "__main__":
    unittest.main()
