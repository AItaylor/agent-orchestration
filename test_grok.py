from dotenv import load_dotenv
import os

load_dotenv()
print(os.getenv("XAI_API_KEY") is not None)