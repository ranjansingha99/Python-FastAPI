"""
MODULE 3: Decorators

Decorators are arguably the MOST important Python concept to understand before 
learning FastAPI. 

A decorator allows you to modify the behavior of a function without changing its source code.
In FastAPI, you bind a URL path to a function using a decorator, like:
@app.get("/users")
def get_users(): ...
"""

import time

# 1. Creating a custom Decorator
# A decorator is just a function that takes a function as input, 
# and returns a new (usually wrapped) function as output.

def execution_timer(func):
    """A decorator that prints how long a function took to execute."""
    
    # 'wrapper' is the function that actually replaces the original one
    def wrapper(*args, **kwargs):
        print(f"--- Calling {func.__name__} ---")
        start_time = time.time()
        
        # Call the original function!
        result = func(*args, **kwargs)
        
        end_time = time.time()
        print(f"--- {func.__name__} took {end_time - start_time:.4f} seconds ---\n")
        
        # Return the original result
        return result
        
    return wrapper

# 2. Using the Decorator
# The @ symbol is syntax sugar. 
# @execution_timer is the exact same as writing: slow_operation = execution_timer(slow_operation)

@execution_timer
def slow_operation(seconds: float):
    print(f"Sleeping for {seconds} seconds...")
    time.sleep(seconds)
    return "Done!"

@execution_timer
def fast_operation():
    print("Done instantly!")
    return 42

# Let's test them out!
result1 = slow_operation(1.5)
result2 = fast_operation()

print(f"Result 1: {result1}")
print(f"Result 2: {result2}")
