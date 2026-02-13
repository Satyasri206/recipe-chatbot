import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"

def generate_recipe(context, ingredients):
    prompt = f"""
You are a recipe assistant.

Ingredients provided by user:
{ingredients}

Relevant recipes:
{context}

Create a clear recipe using only relevant ingredients.
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()
    return response.json()["response"]
    