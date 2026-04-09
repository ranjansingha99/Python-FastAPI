"""
MODULE 6: Your First FastAPI Application!

This is where everything comes together: Type Hinting, Async/Await, Decorators, and Pydantic.
Once you master this, you can wrap any AI Model into a production-ready API!

--- HOW TO RUN THIS FILE ---
Assuming you followed `09_virtual_env.txt` and installed fastapi/uvicorn:

1. Open your terminal in this folder.
2. Ensure your virtual env is active (you see `.venv` in the prompt).
3. Run this command:
   uvicorn 10_first_api:app --reload

4. Open your web browser and go to:
   http://127.0.0.1:8000
   
5. THE MAGIC: Go to the automatically generated documentation!
   http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI
from pydantic import BaseModel
import asyncio

# 1. Create the FastAPI app instance
app = FastAPI(title="My First AI API")

# 2. Define a Pydantic model for incoming JSON requests
class PrompRequest(BaseModel):
    system_prompt: str = "You are a helpful assistant."
    user_message: str

class PromptResponse(BaseModel):
    reply: str
    tokens_used: int

# 3. Create an endpoint using a Decorator
# We map an HTTP GET request on the root path "/" to this function.
@app.get("/")
def read_root():
    return {"message": "Welcome to the API! Go to /docs for the interactive UI."}

# 4. Create an async endpoint handling POST requests
# This mimics an AI Agent receiving a prompt and generating a reply.
@app.post("/chat", response_model=PromptResponse)
async def chat_with_agent(payload: PrompRequest):
    # Here is where you would normally call OpenAI using the asyncio approach
    # For now, we simulate a small delay
    await asyncio.sleep(1.5)
    
    # We pretend the agent did some work
    generated_reply = f"[System Context Added: {payload.system_prompt}] Received message: {payload.user_message}. This is an automated response!"
    
    return PromptResponse(reply=generated_reply, tokens_used=42)

# Go run it and check out the /docs! It's incredible.
