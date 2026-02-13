from pathlib import Path
import json
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_PATH = BASE_DIR / "data" / "raw" / "indian_food.csv"
OUT_DIR = BASE_DIR / "data" / "processed"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def clean_text(text):
    if pd.isna(text):
        return ""
    return text.strip().lower()

def main():
    df = pd.read_csv(RAW_PATH)

    recipes = []
    finetune_samples = []

    for _, row in df.iterrows():
        name = clean_text(row.get("name"))
        ingredients = clean_text(row.get("ingredients"))
        instructions = clean_text(row.get("instructions", ""))

        if not name or not ingredients:
            continue

        recipe_doc = {
            "name": name,
            "ingredients": ingredients,
            "instructions": instructions
        }
        recipes.append(recipe_doc)

        finetune_samples.append({
            "prompt": f"Ingredients: {ingredients}\nCreate a recipe.",
            "response": f"Recipe: {name}\nInstructions: {instructions}"
        })

    with open(OUT_DIR / "recipes.json", "w", encoding="utf-8") as f:
        json.dump(recipes, f, indent=2)

    with open(OUT_DIR / "finetune_data.jsonl", "w", encoding="utf-8") as f:
        for sample in finetune_samples:
            f.write(json.dumps(sample) + "\n")

    print("Processed data saved.")

if __name__ == "__main__":
    main()
