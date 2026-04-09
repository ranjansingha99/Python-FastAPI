"""
MODULE 4: Intro to Pydantic (Data Validation)

Why Pydantic? 
In web development (and AI), you receive data as text (JSON). 
You need to ensure that the JSON actually conforms to what you expect 
(e.g., "age" must be an integer, "email" must have an @ symbol, etc.).

FastAPI uses Pydantic to do this automatically based on Python Type Hints!
"""

# IMPORTANT: You'll need to pip install pydantic to run this file!
# Try: python -m pip install pydantic
# Don't worry, we'll cover installing packages in Module 6. I've put a basic
# exception handler below just in case you run it without installing.

try:
    from pydantic import BaseModel, EmailStr, Field
    from typing import Optional

    # 1. Define a Pydantic Model
    # A Pydantic model is a class that inherits from BaseModel.
    # You declare the shape of the data using standard Python Type Hints.
    
    class UserProfile(BaseModel):
        username: str
        email: str # In real apps, you'd use EmailStr to validate it's a real email!
        age: int = Field(gt=0, description="Age must be greater than 0")
        bio: Optional[str] = None # Optional field
        
    print("--- Pydantic Example ---")
    
    # 2. Parsing Valid Data
    # Imagine this is a JSON payload coming from the internet
    input_data = {
        "username": "AI_Coder",
        "email": "coder@ai.com",
        "age": 25,
        "extra_field": "This will be ignored"
    }
    
    # We pass the dictionary into the Model
    user = UserProfile(**input_data)
    
    # It parses successfully into an object with autocomplete!
    print(f"Successfully Parsed Object: {user}")
    print(f"Access attribute nicely: {user.username} is {user.age} years old.")
    
    # It can also spit the data back out as a Dictionary or JSON string!
    print("\nBack to Dictionary:")
    print(user.model_dump())
    
    
    # 3. Catching Invalid Data
    print("\n--- Invalid Data Error Handling ---")
    bad_data = {
        "username": "ErrorProne",
        "email": "bademail",
        "age": "Twenty Five" # Uh oh, this is a string, not an integer!
    }
    
    from pydantic import ValidationError
    try:
        bad_user = UserProfile(**bad_data)
    except ValidationError as e:
        print("Pydantic caught an error! The data was invalid:")
        print(e)
        
except ImportError:
    print("WARNING: Pydantic is not installed yet!")
    print("We will learn how to install packages in Module 6.")
    print("Preview the file's source code to see how awesome Pydantic is.")
