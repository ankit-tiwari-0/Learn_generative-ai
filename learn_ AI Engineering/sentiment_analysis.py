import os
import dotenv
from openai import OpenAI

dotenv.load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

class Analyzer:
    def __init__(self):
      self.llm = OpenAI(
          api_key= api_key,
          base_url='https://api.groq.com/openai/v1'
      )  

      self.messages = [
          {
              'role' : 'system',
              'content': '''Classify the sentiment of the text as positive, negative, or neutral '''
          }
      ]

    def sentiment_analysis(self,text):
        response = self.llm.chat.completions.create(
            model='openai/gpt-oss-120b',
            temperature=0.1,
            messages=[
                *self.messages,
                {'role' : 'user','content':text}
            ]
        )

        return response.choices[0].message.content

 
def main():
    analyzer = Analyzer()
    sentiment = analyzer.sentiment_analysis("the movie is perfect")

    print(sentiment)


if __name__ == '__main__':
    main()    