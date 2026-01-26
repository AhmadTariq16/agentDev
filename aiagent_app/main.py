from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import config
from agents.gemini_agent import ask_gemini

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"], 
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    prompt: str

@app.get("/")
async def home():
    return {"message": "Hello World"}

@app.post("/chat")
async def chat_endpoint(request: ChatRequest):
    print(f"Received prompt: {request.prompt}")
    
    # CALL the function from your agents/gemini_logic.py
    llm_response = ask_gemini(request.prompt)
    
    # RETURN the actual response from Gemini
    return {"text": llm_response, "status": "success"}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)