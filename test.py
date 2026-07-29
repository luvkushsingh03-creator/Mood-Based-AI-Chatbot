import os
from dotenv import load_dotenv

# Load .env from the current project folder
loaded = load_dotenv()

print("Loaded:", loaded)

api_key = os.getenv("MISTRAL_API_KEY")

if api_key:
    print("✅ API Key Found")
    print("First 10 characters:", api_key[:10] + "...")
else:
    print("❌ API Key Not Found")