import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

conversation = [
    {
        "role": "user",
        "parts": [{"text": "My name is John. i am a software engineer."}]
    },
    {
        "role": "model",
        "parts": [{"text": "Nice to meet you, John."}]
    }
]