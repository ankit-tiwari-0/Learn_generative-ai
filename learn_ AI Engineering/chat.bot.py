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
     self.iteration = 0

  
  def trime_message(self, max_number=4):
     if len(self.messages) < max_number:
        return
     system_messages = [m for m in self.messages if m['role'] == 'system']
     other_messages = [m for m in self.messages if m['role'] != 'system']

     trime_message = other_messages[-max_number:]

     self.messages = [*system_messages, *trime_message]


  def summarize_messages(self):
     if self.iteration % 5 != 0:
        return
     system_messages = [m for m in self.messages if m['role'] == 'system']
     other_messages = [m for m in self.messages if m['role'] != 'system']
     other_messages[0:5]
     other_messages[5:0]

     early_messages, last_messages = (
     other_messages[0:5], other_messages[5:])

     response = self.llm.chat.completions.create(
      model='openai/gpt-oss-20b',
      messages=[
        {
          'role': 'system',
          'content': 'Summarize these messages concisely, keeping key facts and decisions.'
        }, *early_messages
      ]
     )

     summarized_message = {
      'role': 'system',
      'content': f'''This is a summary of the five early messages:
      {response.choices[0].message.content}'''
     }
     self.messages = [*system_messages, summarized_message, *last_messages]
     print("succefull")
    
     
  def bot(self, message):
    self.messages.append({
        'role': 'user',
        'content': message
    })

    response = self.llm.chat.completions.create(
        model='openai/gpt-oss-120b',
        messages=self.messages,
        stream=True
    )

    response_text = ''

    for chunk in response:
        if chunk.choices:
            delta = chunk.choices[0].delta.content

            if delta:
                print(delta, end='', flush=True)
                response_text += delta

        if chunk.usage:
            self.tokens_count += chunk.usage.total_tokens
            self.input_token += chunk.usage.prompt_tokens
            self.output_token += chunk.usage.completion_tokens

    print()

    self.messages.append({
        'role': 'assistant',
        'content': response_text
    })
    # self.trime_message()
    self.summarize_messages()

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

      if token_size > 20:
        print("Tera Token bahut baada hai")
        continue
      if self.tokens_count > 300:
        print("your total limit is exceeded for today")
        break
      self.bot(user_input)


  def report(self):
    for message in self.messages:
        print(f"\nRole: {message['role']}")
        print(f"Content: {message['content']}")
        print("-" * 50)

    print(f'consume token: {self.tokens_count}')
    print(f'${(self.input_token * 0.05 + self.output_token * 0.08) / 1000000}')

    print(f'consume token: {self.tokens_count}')

    print(f'${(self.input_token * 0.05 + self.output_token * 0.08) / 1000000}')

def main():
  bot = ChatBot()
  bot.chat()
  bot.report()


 

if __name__ == '__main__': 
   main()


  # python -m pipenv run python chat.bot.py


