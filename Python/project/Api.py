

import os
from google import genai
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

response3 = requests.get(
    "https://api.frankfurter.dev/v2/rate/USD/INR",
    timeout=10
)

response3.raise_for_status()

rate = response3.json()["rate"]

# Give LLM data
prompt = f'''
I have 200 NVIDIA stocks, today the price is 215$.
How much money will I get in Indian rupees if I sell them all today?
Today's USD to INR conversion rate is {rate}.
'''

try:
    answer = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    ).text

except Exception as e:
    answer = f"Error occurred while generating text: {e}"

print(answer)