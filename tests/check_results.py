"""Check that an executed copy of project.ipynb reports the test accuracies in the README.

Also checks that the results tables in README.md and in the notebook's Results cell
show the same numbers.

Usage: python tests/check_results.py path/to/executed/project.ipynb
"""
import json
import re
import sys
from pathlib import Path

EXPECTED = {
    "Decision Tree Classifier": 0.75758,
    "Our Model": 0.75325,
    "Support Vector Machine": 0.74459,
    "Gaussian NB": 0.74026,
    "Logistic Regression Classifier": 0.73593,
    "Random Forest Classifier": 0.72727,
    "ANN": 0.68398,
}

# Row names in the README and notebook results tables.
TABLE_NAMES = {
    "Decision Tree": "Decision Tree Classifier",
    "SVM": "Support Vector Machine",
    "Gaussian NB": "Gaussian NB",
    "Random Forest": "Random Forest Classifier",
    "Logistic Regression": "Logistic Regression Classifier",
    'Stacking ("Our Model")': "Our Model",
    "ANN": "ANN",
}

README = Path(__file__).resolve().parent.parent / "README.md"

PATTERN = re.compile(r"Accuracy of '(.+?)', for Diabetes Prediction \(On Testing Data\) is : ([0-9.]+)")
ROW = re.compile(r"^\|\s*\**(.+?)\**\s*\|\s*\**([0-9.]+)%", re.M)


def check_table(label, text):
    """Return True if every model in EXPECTED is in the table with the right accuracy."""
    rows = {}
    ok = True
    for name, value in ROW.findall(text):
        name = TABLE_NAMES.get(name, name)
        if name in rows:
            print(f"FAIL {label} table, {name}: more than one row")
            ok = False
        rows[name] = float(value)
    for name, want in EXPECTED.items():
        got = rows.get(name)
        # The table has 2 decimals, so allow half a step plus the rounding in EXPECTED.
        if got is None or abs(got - want * 100) > 0.006:
            print(f"FAIL {label} table, {name}: expected {want * 100:.2f}%, got {got}")
            ok = False
    if ok:
        print(f"ok   {label} table")
    return ok


def main(path):
    with open(path, encoding="utf-8") as f:
        nb = json.load(f)
    found = {}
    results_cell = ""
    for cell in nb["cells"]:
        if cell["cell_type"] == "markdown" and "".join(cell["source"]).startswith("## Results"):
            results_cell = "".join(cell["source"])
        for out in cell.get("outputs", []):
            if out.get("output_type") == "error":
                sys.exit(f"cell raised {out['ename']}: {out['evalue']}")
            for name, value in PATTERN.findall("".join(out.get("text", ""))):
                found[name] = float(value)
    failed = False
    for name, want in EXPECTED.items():
        got = found.get(name)
        ok = got is not None and abs(got - want) < 1e-5
        failed |= not ok
        print(f"{'ok  ' if ok else 'FAIL'} {name}: expected {want}, got {got}")
    failed |= not check_table("notebook", results_cell)
    failed |= not check_table("README", README.read_text(encoding="utf-8"))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main(sys.argv[1])
