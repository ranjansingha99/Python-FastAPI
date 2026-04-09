"""
MODULE 5: Asynchronous Programming (The Secret Sauce of FastAPI)

Why Async?
When an AI agent calls OpenAI, or your API queries a Database, there is "waiting" time.
In synchronous Python, the whole program freezes while waiting.
In asynchronous Python (using `async` and `await`), while your program waits 
for OpenAI to respond, it goes and handles *other* user requests!

This is why FastAPI handles high traffic so beautifully.
"""

import asyncio
import time

# 1. Defining an asynchronous function 
# You use `async def` instead of just `def`.
async def fetch_data_from_ai(prompt: str, delay: int) -> str:
    print(f"Waiting for AI response for prompt: '{prompt}'...")
    
    # We use await to tell Python: "I'm going to wait here. Feel free to 
    # go do other things while I wait!"
    # asyncio.sleep is a non-blocking alternative to time.sleep
    await asyncio.sleep(delay) 
    
    return f"[AI Response to '{prompt}']"

async def main():
    start_time = time.time()
    
    # 2. Sequential vs Concurrent Execution
    print("--- 1. Calling them sequentially (SLOW) ---")
    # Awaiting one by one blocks the current function
    res1 = await fetch_data_from_ai("Hello", 2)
    res2 = await fetch_data_from_ai("How are you?", 2)
    print(f"Result 1: {res1}, Result 2: {res2}")
    mid_time = time.time()
    print(f"Sequential took: {mid_time - start_time:.2f} seconds\n")
    
    print("--- 2. Calling them concurrently (FAST) ---")
    # We fire them both off at the same time and wait for BOTH to finish.
    # Notice it takes ~2 seconds instead of ~4!
    tasks = [
        fetch_data_from_ai("Who built you?", 2),
        fetch_data_from_ai("What is Python?", 2)
    ]
    
    # asyncio.gather runs multiple async tasks concurrently
    results = await asyncio.gather(*tasks)
    print(f"Results: {results}")
    end_time = time.time()
    print(f"Concurrent took: {end_time - mid_time:.2f} seconds")

# 3. Running the event loop
# To start an async application from a normal synchronous Python script,
# you must use asyncio.run passing your main async function.
# (FastAPI does this part for you automatically under the hood).
if __name__ == "__main__":
    asyncio.run(main())
