"""Izpilda notebook izolētā kodolā ar lokāliem un iekļautiem datiem.

No saknes: python lessons/07_notebooks_json/verify_notebooks.py
Nepieciešami requirements-bonus.txt, nbclient un nbformat.
"""
import json
import os
import shutil
import tempfile
from pathlib import Path

import nbformat
from nbclient import NotebookClient

LESSON = Path(__file__).resolve().parent
ROOT = LESSON.parents[1]
NOTEBOOKS = sorted(LESSON.glob("*.ipynb")) + sorted(
    (LESSON / "live_coding").glob("*.ipynb")
)
EXPORTS = {
    "06_expense_analysis.ipynb": ("lesson07_csv_chart.png", "lesson07_csv_totals.json"),
    "09_json_files_and_analysis.ipynb": (
        "lesson07_notebook_chart.png", "lesson07_notebook_totals.json"
    ),
}


def execute(notebook, cwd):
    doc = nbformat.read(notebook, as_version=4)
    nbformat.validate(doc)
    NotebookClient(
        doc, timeout=180, kernel_name="python3",
        resources={"metadata": {"path": str(cwd)}},
    ).execute()
    for name in EXPORTS.get(notebook.name, ()):
        artifact = cwd / "output" / name
        assert artifact.is_file() and artifact.stat().st_size > 0, artifact
        if artifact.suffix == ".json":
            totals = json.loads(artifact.read_text(encoding="utf-8"))
            assert round(sum(totals.values()), 2) == 35.0
    print(f"OK: {notebook.name} ({cwd.name})", flush=True)


def main():
    os.environ.setdefault("MPLBACKEND", "Agg")
    with tempfile.TemporaryDirectory() as temporary:
        root = Path(temporary)
        checkout = root / "checkout"
        shutil.copytree(ROOT / "datasets", checkout / "datasets")
        local_lesson = checkout / "lessons" / LESSON.name
        local_lesson.mkdir(parents=True)
        for notebook in NOTEBOOKS:
            standalone = root / "standalone" / notebook.stem
            standalone.mkdir(parents=True, exist_ok=True)
            for cwd in (checkout, local_lesson, standalone):
                output = cwd / "output"
                if output.exists():
                    shutil.rmtree(output)
                execute(notebook, cwd)
    print(f"Pārbaudīti {len(NOTEBOOKS)} notebook trīs darba vidēs.")


if __name__ == "__main__":
    main()
