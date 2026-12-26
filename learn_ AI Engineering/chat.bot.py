import os
import dotenv
from openai import OpenAI
dotenv.load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

llm = OpenAI(
    api_key=api_key,
    base_url='https://api.groq.com/openai/v1'
)

def bot(message):
 response = llm.chat.completions.create(
   model= 'openai/gpt-oss-120b',
   messages = [{
     'role': 'user',
     'content': message
   }])
 
 return response.choices[0].message.content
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

  # python -m pipenv run python chat.bot.py


