# test_grok_connection.py  (or append to your existing file)

from dotenv import load_dotenv
import os
from langchain_xai import ChatXAI

# Load environment variables (including the API key)
load_dotenv()

# Basic verification
print("API key loaded:", os.getenv("XAI_API_KEY") is not None)

# Initialize the model
llm = ChatXAI(model="grok-4-1-fast-reasoning")  # You can also try "grok-3" or other available models later

# Send a simple message
response = llm.invoke("Hello from Michael. Please confirm that you are receiving this message and tell me today's date according to you.")

# Display the model's reply
print("\nGrok's response:")
print(response.content)