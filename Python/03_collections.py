"""
MODULE 2: Collections & Data Structures

Data coming into your APIs (or agents) will primarily be JSON.
Python's Dictionaries and Lists are perfectly suited for representing JSON.
"""

# 1. Lists (Ordered, mutable sequences)
# Perfect for storing an ordered history of messages in a chat application.
chat_history = ["Hello", "How can I help you?", "What is FastAPI?"]
chat_history.append("FastAPI is an amazing web framework.") # Adding an item
print(f"Last message: {chat_history[-1]}") # Using negative indexing to get the last item


# 2. Dictionaries (Key-Value pairs)
# The equivalent of a JSON object. Keys must be strings or numbers, values can be anything.
user_profile = {
    "username": "AI_Enthusiast",
    "email": "user@example.com",
    "is_premium": True,
    "roles": ["admin", "developer"]
}

print(f"\nUser Email: {user_profile['email']}")

# Adding a new key-value pair
user_profile["api_credits"] = 1000

# Iterating over a dictionary
print("\nUser Profile Data:")
for key, value in user_profile.items():
    print(f"- {key}: {value}")


# 3. Tuples (Ordered, IMMUTABLE sequences)
# Like lists, but you CANNOT change them after they are created. 
# They are faster and safer when you know the data shouldn't change.
coordinates = (40.7128, -74.0060)
# coordinates[0] = 41.0  <-- This would throw an error!
print(f"\nLatitude: {coordinates[0]}")

# You can "unpack" tuples easily:
lat, lon = coordinates
print(f"Unpacked -> Lat: {lat}, Lon: {lon}")


# 4. Sets (Unordered collections of UNIQUE items)
# Great for removing duplicates and doing fast membership testing (e.g., "is item X in my set?").
visited_urls = {"https://example.com/page1", "https://example.com/page2"}
visited_urls.add("https://example.com/page3")
visited_urls.add("https://example.com/page1") # Won't add it again, it's unique!

print(f"\nUnique visited URLs count: {len(visited_urls)}")
print(f"Did we visit page 3? {'https://example.com/page3' in visited_urls}")
