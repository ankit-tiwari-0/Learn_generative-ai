import os
import dotenv
from openai import OpenAI
dotenv.load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

llm = OpenAI(
    api_key=api_key,
    base_url='https://api.groq.com/openai/v1'
)

messages = [
  {
    'role': 'system',
    'content': '''You are a helpful assistant. Your name is Priya_bot. 
    Introduce yourself in the first message.Give short and helpful answer'''
  }
]

tokens_count = 0

def bot(message):
 global tokens_count
 messages.append({
    'role': 'user',
    'content': message
 })
 response = llm.chat.completions.create(
   model= 'openai/gpt-oss-120b',
   messages = messages)

 response_text =response.choices[0].message.content
 messages.append({
   'role': 'assistant',
   'content': response_text
 }) 

 tokens_count = tokens_count + response.usage.total_tokens
 return response_text

def chat():
   while True:
     user_input = input('Ask something: (type "q" to terminate):'.strip().lower())
     if user_input == 'q':
       print("Good Luck")
       break
     bot_answer = bot(user_input)
  
     print(bot_answer)

def main():
 chat()
if __name__ == '__main__': 
  main()
  print(f'consume {tokens_count}')

  # python -m pipenv run python chat.bot.py


