from fastapi import FastAPI
from src.api.routes import router

app = FastAPI(title="Recipe Chatbot")
app.include_router(router)
