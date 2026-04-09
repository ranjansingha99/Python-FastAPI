"""
MODULE 4: Object-Oriented Programming (OOP)

OOP allows you to encapsulate data and behavior together. It's required for
working with things like Database ORMs (SQLAlchemy) and Data Models (Pydantic).
"""

# 1. Defining a Class
class AIModel:
    # This is a class variable, shared across all instances
    organization = "AI Labs"
    
    # The __init__ method is the constructor. It initializes the instance.
    # `self` refers to the specific object being created (like `this` in Java/JS).
    def __init__(self, name: str, version: int):
        self.name = name          # Instance variable
        self.version = version    # Instance variable
        self.is_trained = False
        
    # An instance method
    def train(self, data_size_gb: int):
        print(f"Training {self.name} on {data_size_gb}GB of data...")
        self.is_trained = True
        
    def generate_response(self, prompt: str) -> str:
        if not self.is_trained:
            return "Error: Model needs training first!"
        return f"[{self.name} v{self.version}] Response to '{prompt}'"


# 2. Creating Instances (Objects)
gpt = AIModel("GenerativeBot", 4)
claude = AIModel("Assistant", 3)

# 3. Calling Methods & Accessing Attributes
print(f"Gpt is trained: {gpt.is_trained}")

# Notice we don't pass 'self', Python does it automatically
gpt.train(100)
print(gpt.generate_response("Summarize this text."))

print(claude.generate_response("Summarize this text.")) # Claude hasn't been trained!


# 4. Inheritance
# Creating a child class that inherits from a parent rank
class ChatModel(AIModel):
    def __init__(self, name: str, version: int, system_prompt: str):
        # Call the parent class's constructor
        super().__init__(name, version)
        self.system_prompt = system_prompt
        
    # Overriding a parent's method
    def generate_response(self, prompt: str) -> str:
        if not self.is_trained:
            return "Error: Chat Model needs training!"
        
        return f"[{self.name}] System: {self.system_prompt} | Reply: '{prompt}' processed."

chat_agent = ChatModel("HelpBot", 1, "You are a helpful assistant.")
chat_agent.train(5)
print("\n" + chat_agent.generate_response("How do I code in Python?"))
