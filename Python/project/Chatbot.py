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
    },
    {
        "role": "user",
        "parts": [{"text": "who is john?"}]
    }
]

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=conversation
)

print(response.text)