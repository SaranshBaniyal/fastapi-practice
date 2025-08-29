from fastapi import FastAPI
from enum import Enum

app = FastAPI()

class ModelName(str, Enum):
    chatgpt="chatgpt"
    gemini="gemini"
    claude="claude"

@app.get("/items/{model_name}")
async def read_items(model_name: ModelName):
    return {"model": model_name}