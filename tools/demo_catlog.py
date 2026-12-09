
import json
from pathlib import Path

CATALOG = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "demo_catalog.json"
)


def load_catalog():
    with CATALOG.open(encoding="utf-8") as file:
        return json.load(file)
