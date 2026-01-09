import json
from fastapi import FastAPI, Body
from ollama import Client
"""
    This code is for testing purpose.
"""
app = FastAPI()
client = Client(
    host="http://localhost:11434"
)

@app.get("/")
def home():
    return {"Welcome to Ollama"}

@app.post("/chat")
def chat(
        message : str = Body(..., description= "The message")
):
    message = {
        "title": "One Piece",
        "author": "Echiro Oda",
        "summary": "Search for gold treasure"
    }

    response = client.chat(model="llama2:latest", messages=[
                {
                    "role": "system",
                    "content": "You are a book editor."
                },
                {
                    "role": "user",
                    "content": f"Summarize the following book content :\n{json.dumps(message)}"
                }
    ])
    return {"response": response.message.content}
