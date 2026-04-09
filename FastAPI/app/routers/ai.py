import asyncio
from fastapi import APIRouter, BackgroundTasks
from fastapi.responses import StreamingResponse

router = APIRouter(prefix="/ai", tags=["AI Agent"])

# --- Background Task Simulation ---
def process_todos_in_background(task_id: str):
    # This simulates a slow AI process (like summarizing 1000 items)
    import time
    time.sleep(5)
    print(f"Background task {task_id} completed: Todos summarized! (Simulated)")

@router.post("/summarize-todos")
async def start_summarize_task(background_tasks: BackgroundTasks):
    task_id = "TASK-1234"
    # Send the heavy lifting to the background
    background_tasks.add_task(process_todos_in_background, task_id)
    # Immediately return a response to the user
    return {"message": "Summarization task started.", "task_id": task_id}

# --- Server-Sent Events (Streaming) Simulation ---
async def fake_ai_streamer(prompt: str):
    # This simulates ChatGPT streaming tokens back to the client
    fake_response_tokens = [
        "This ", "is ", "a ", "simulated ", "streamed ", 
        "response ", "for ", f'"{prompt}". '
    ]
    for token in fake_response_tokens:
        await asyncio.sleep(0.3)  # simulate network/generation latency
        yield f"data: {token}\n\n"
    yield "data: [DONE]\n\n"

@router.get("/chat-stream")
async def chat_with_ai(prompt: str):
    return StreamingResponse(
        fake_ai_streamer(prompt),
        media_type="text/event-stream"
    )
