import os
import dotenv
from openai import OpenAI
import tiktoken

dotenv.load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

class ChatBot:
  def __init__(self):

     self.llm = OpenAI(
     api_key=api_key,
     base_url='https://api.groq.com/openai/v1'
     )

     self.messages = [
        {
          'role': 'system',
          'content': '''You are a helpful assistant. Your name is Priya_bot. 
        Introduce yourself in the first message.Give short and helpful answer'''
        }
         ] 

     self.tokens_count = 0
     self.input_token = 0
     self.output_token = 0

  def bot(self,message):
    self.messages.append({
       'role': 'user',
       'content': message
    })
    response = self.llm.chat.completions.create(
      model='openai/gpt-oss-120b',
      messages=self.messages)

    response_text = response.choices[0].message.content
    self.messages.append({
      'role': 'assistant',
      'content': response_text
    })

    self.tokens_count += response.usage.total_tokens
    self.input_token += response.usage.prompt_tokens
    self.output_token += response.usage.completion_tokens

    return response_text

  def chat(self):
    encoding = tiktoken.get_encoding('cl100k_base')
    while True:
      user_input = input('Ask something: (type "q" to terminate): ').strip().lower()
      if user_input == 'q':
        print("Good Luck")
        break
      print(encoding.encode(user_input))
      token_size = (len(encoding.encode(user_input))) #use of this is to add prompt limit

      if token_size > 10:
        print("Tera Token bahut baada hai")
        continue
      bot_answer = self.bot(user_input)

      print(bot_answer)

  def report(self):
    for message in self.messages:
      print(message)

    print(f'consume token: {self.tokens_count}')

    print(f'${(self.input_token * 0.05 + self.output_token * 0.08) / 1000000}')

def main():
  bot = ChatBot()
  bot.chat()
  bot.report()


 

if __name__ == '__main__': 
   main()


  # python -m pipenv run python chat.bot.py


