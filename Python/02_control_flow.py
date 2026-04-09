"""
MODULE 1: Control Flow

Next up: If/Else statements, and Loops. You'll use these to handle API logic,
iterate through elements found by AI agents, and validate data.
"""

# 1. If / Elif / Else
# Python uses indentation (tabs or spaces, not braces {}) to group code blocks.
status_code = 200

if status_code == 200:
    print("Success! Data retrieved.")
elif status_code == 404:
    print("Error: Resource not found.")
else:
    print(f"Unknown status code: {status_code}")


# 2. For Loops
# Useful for iterating over a sequence (like a list of items or lines of text from an LLM).
models = ["GPT-4", "Claude 3", "Gemini Ultra"]

print("\nAvailable Models:")
for model in models:
    print(f"- {model}")

# Iterate using a range
print("\nCountdown to launch:")
for i in range(3, 0, -1):
    print(i)


# 3. While Loops
# Loops until a condition becomes false.
retry_count = 0
max_retries = 3

print("\nSimulating network request...")
while retry_count < max_retries:
    retry_count += 1
    print(f"Attempt {retry_count}...")
    # Imagine we hit a success condition here and break out of the loop
    if retry_count == 2:
        print("Success on attempt 2!")
        break # Exit the loop immediately


# 4. List Comprehensions (Pythonic Magic ✨)
# A very concise way to build lists. You'll see this everywhere in professional Python code.

# Let's say we have prices in dollars and want to convert them to cents
prices_in_dollars = [10, 20, 5, 50]

# Standard way:
prices_in_cents = []
for price in prices_in_dollars:
    prices_in_cents.append(price * 100)

# List Comprehension way (cleaner, faster):
# Syntax: [expression for item in list]
cents_comprehension = [price * 100 for price in prices_in_dollars]

print(f"\nPrices in cents: {cents_comprehension}")

# You can even add an IF condition!
expensive_items = [price for price in prices_in_dollars if price > 15]
print(f"Expensive items (> $15): {expensive_items}")
