# 🍽️ Recipe Chatbot

FAISS + FastAPI + Ollama (LoRA-ready)

A recipe recommendation chatbot that suggests relevant recipes based on user-provided ingredients.
The system uses FAISS vector search for fast semantic retrieval, a FastAPI backend, and is designed to optionally integrate an open-source LLM via Ollama.

🔹 The project follows a Retrieval-Augmented Generation (RAG) design.
🔹 LoRA fine-tuning configuration is included for future extension but is not required for correct functioning.

📌 Features

Ingredient-based recipe recommendation

Semantic similarity search using FAISS

Hybrid filtering using ingredient overlap (reduces irrelevant results)

REST API built with FastAPI

CLI chatbot interface

Open-source LLM support via Ollama

LoRA fine-tuning configuration (prepared, optional)

🏗️ System Architecture
User Ingredients
      ↓
FAISS Vector Retrieval (Recipe Embeddings)
      ↓
Ingredient Overlap Filtering
      ↓
Relevant Recipe Context
      ↓
(Optional) Ollama LLM
      ↓
Final Recipe Suggestions

🔧 Tech Stack

Python 3.10

FastAPI – backend API

FAISS – vector similarity search

Sentence Transformers – embeddings

Ollama – open-source LLM runtime (optional)

LoRA / PEFT – fine-tuning configuration (prepared)

🚀 Server Setup
1️⃣ Create Virtual Environment
python -m venv env


Activate:

##### Linux / macOS
source env/bin/activate

##### Windows
env\Scripts\activate

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ (Optional) Install & Run Ollama

⚠️ Ollama is optional.
The chatbot works without it using FAISS retrieval alone.

Install Ollama from: https://ollama.com

Start Ollama backend:

ollama serve


Pull a model (one-time):

ollama pull llama3


Ollama runs locally at:

http://localhost:11434

🧠 Dataset Preparation (Optional)

If starting from raw CSV:

python finetuning/prepare_data.py


✔ Cleans raw dataset
✔ Converts to structured JSON

If you already have recipes in JSON format, this step can be skipped.

📐 Embeddings & FAISS Index

Build the vector index (run from project root):

python -m src.embeddings.build_index


✔ Generates embeddings
✔ Builds FAISS index
✔ Stores metadata for retrieval

🔌 API Integration (FastAPI)

Start the backend server:

uvicorn src.api.app:app --reload


API runs at:

http://127.0.0.1:8000

📥 Sample API Request

POST /chat

{
  "ingredients": ["rice", "milk", "sugar", "cardamom"],
  "top_k": 3
}

⚠️ Important Request Format Note

ingredients must be a list of strings

❌ Not a single comma-separated string

Correct ✅:

{
  "ingredients": ["rice", "milk", "sugar"]
}


Incorrect ❌:

{
  "ingredients": "rice, milk, sugar"
}

💬 Chatbot UI (CLI)

Start the CLI chatbot:

python ui/cli_chat.py

Example Interaction
Enter ingredients (comma separated): potato, garam masala, salt

🔍 Suggested Recipes:

🍲 aloo matar  (score: 0.66)
   Ingredients: potato, peas, chillies, ginger, garam masala, garlic

🍲 aloo shimla mirch  (score: 0.65)
   Ingredients: potato, shimla mirch, garam masala, amchur powder, salt

🍲 aloo tikki  (score: 0.62)
   Ingredients: rice flour, potato, bread crumbs, garam masala, salt

🧪 Retrieval Strategy (Why Results Are Accurate)

The system uses hybrid retrieval:

Semantic similarity (FAISS cosine similarity)

Ingredient overlap filtering

Minimum overlap ratio threshold

This avoids irrelevant matches (e.g., unrelated rice dishes).

🔮 Fine-Tuning (Optional – Future Work)

LoRA configuration included in finetuning/lora_config.yml

Not required for current functionality

Useful if:

Domain-specific reasoning is needed

Dataset grows significantly

Natural language explanations are required
