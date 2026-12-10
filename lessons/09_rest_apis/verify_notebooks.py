"""Izpilda lesson 9 notebook atsevišķā pagaidu darba mapē bez API pieprasījumiem."""
import json
import os
import tempfile
from pathlib import Path

import nbformat
from nbclient import NotebookClient

LESSON = Path(__file__).resolve().parent
EXPECTED = {
    "04_json_api_and_pandas.ipynb": ("lesson09_recipes", "recipes.csv", 18),
    "05_real_world_weather_analysis.ipynb": ("lesson09_weather", "weather.csv", 90),
    "06_lesson09_independent_practice.ipynb": ("lesson09_practice", "selected.csv", 3),
}

def main():
    import pandas as pd
    os.environ.setdefault("MPLBACKEND", "Agg")
    for path in sorted(LESSON.glob("*.ipynb")):
        with tempfile.TemporaryDirectory() as temp:
            cwd = Path(temp)
            doc = nbformat.read(path, as_version=4)
            nbformat.validate(doc)
            # Pārbauda arī Excel izvēles zaru, nemainot avota notebook.
            if path.name == "04_json_api_and_pandas.ipynb":
                for cell in doc.cells:
                    if cell.cell_type == "code" and "EXCEL = False" in cell.source:
                        cell.source = cell.source.replace("EXCEL = False", "EXCEL = True")
            NotebookClient(doc, timeout=120, kernel_name="python3",
                           resources={"metadata": {"path": str(cwd)}}).execute()
            if path.name in EXPECTED:
                directory, filename, count = EXPECTED[path.name]
                folder = cwd / "output" / directory
                assert len(pd.read_csv(folder / filename)) == count, path.name
                if path.name != "06_lesson09_independent_practice.ipynb":
                    assert json.loads((folder / "metadata.json").read_text(encoding="utf-8"))["synthetic"]
                if path.name == "04_json_api_and_pandas.ipynb":
                    assert len(pd.read_excel(folder / "recipes.xlsx", sheet_name="Recipes")) == 18
                    assert len(pd.read_csv(folder / "ingredients.csv")) == 54
            print(f"OK: {path.name}", flush=True)

if __name__ == "__main__":
    main()
