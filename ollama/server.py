from fastapi import FastAPI, Body
from ollama import Client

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
    response = client.chat(model="llama2:latest", messages=[
        {"role":"user", "content": message}
    ])
    return {"response": response.message.content}
