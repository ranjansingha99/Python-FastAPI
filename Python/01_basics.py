"""
MODULE 1: Core Python & Modern Syntax

In order to build AI Agents and robust APIs using FastAPI, you need
to write clean, type-safe Python code. Variables are how we store data.
"""

from typing import Optional, List, Dict

print("--- Welcome to Python ---")

# 1. Variables and Basic Types
# In Python, you don't *have* to declare types, but it's HIGHLY recommended for FastAPI.
name: str = "Assistant"
version: float = 1.0
is_active: bool = True
model_parameters: int = 175_000_000_000  # You can use underscores to make large numbers readable

print(f"Agent Name: {name}, Active: {is_active}")

# 2. Type Hinting (CRUCIAL FOR FASTAPI)
# Type hints tell editors and frameworks what kind of data to expect.
# FastAPI uses these to automatically validate incoming JSON data.

def generate_greeting(user_name: str, age: int) -> str:
    # This function expects a string and an integer, and returns a string
    return f"Hello, {user_name}! You are {age} years old."

greeting = generate_greeting("Developer", 25)
print(greeting)

# 3. Optional Types
# Sometimes a value could be a specific type OR None. This is common in APIs (e.g., an optional query parameter).
# We use `Optional[type]` for this.

def process_search_query(query: str, limit: Optional[int] = None) -> str:
    if limit:
        return f"Searching for '{query}', returning max {limit} results."
    else:
        return f"Searching for '{query}', returning all results."

print(process_search_query("AI Models"))
print(process_search_query("FastAPI Tutorial", limit=5))

# --- EXERCISE ---
# Try creating a variable named `api_key` that is explicitly typed as a string.
# Print it out using an f-string (like the greetings above).
