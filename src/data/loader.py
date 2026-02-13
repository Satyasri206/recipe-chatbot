import json
from pathlib import Path

DATA_PATH = Path("data/processed/recipes.json")

def load_recipes():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)
