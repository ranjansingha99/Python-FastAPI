"""
MODULE 3: Functions and Scope

Functions are how we organize code. We'll explore specialized parameters
which you'll often see in library code.
"""

from typing import Dict, Any

# 1. *args (Positional arguments)
# Allows you to pass a variable number of arguments to a function. They become a Tuple.
def calculate_total(*args: int) -> int:
    total = sum(args) # 'args' is a tuple of all passed spatial arguments
    print(f"Adding all numbers: {args} -> {total}")
    return total

calculate_total(10, 20, 30)
calculate_total(5, 5)


# 2. **kwargs (Keyword arguments)
# Allows you to pass a variable number of KEYWORD arguments. They become a Dictionary.
# Super common when wrapping other APIs or passing configuration options.
def create_model_config(model_name: str, **kwargs: Any) -> Dict[str, Any]:
    config = {
        "model": model_name,
        "parameters": kwargs # 'kwargs' is a dictionary of extra keyword arguments
    }
    return config

print("\nModel Config:")
# Notice how we pass temperature and max_tokens as keyword args!
print(create_model_config("gpt-4", temperature=0.7, max_tokens=1000, streaming=True))


# 3. First-Class Functions & Lambda Functions
# In Python, functions are objects! You can pass them as arguments to other functions.

def add_exclamation(text: str) -> str:
    return text + "!!!"

def process_text(text: str, operation_func) -> str:
    # We call the function passed in
    return operation_func(text)

print(f"\nProcessed Text: {process_text('Learning Python', add_exclamation)}")

# Lambda functions are tiny, anonymous, inline functions.
# Syntax: lambda arguments: expression
# Often used for sorting or mapping.

data = [("Alice", 25), ("Bob", 20), ("Charlie", 30)]
# Let's sort the list of tuples by the second item (Age) using a lambda function as the 'key'
sorted_data = sorted(data, key=lambda person: person[1]) 
print(f"\nSorted by Age: {sorted_data}")
