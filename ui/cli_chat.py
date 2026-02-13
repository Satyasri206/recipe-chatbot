import requests

API_URL = "http://127.0.0.1:8000/chat"

print("🍽️ Recipe Chatbot (type 'exit' to quit)")
print("-" * 40)

while True:
    user_input = input("\nEnter ingredients (comma separated): ").strip()

    if user_input.lower() == "exit":
        break

    payload = {
        "ingredients": user_input,   # ✅ STRING, NOT LIST
        "top_k": 5
    }

    response = requests.post(API_URL, json=payload)

    if response.status_code != 200:
        print(f"❌ Error: {response.status_code} {response.text}")
        continue

    data = response.json()

    print("\n🔍 Suggested Recipes:\n")
    for r in data["recipes"]:
        print(f"🍲 {r['name']} (score: {r['score']:.2f})")
        print(f"   Ingredients: {r['ingredients']}\n")
