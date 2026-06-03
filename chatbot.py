from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

user_question = input("Ask me anything: ")

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages= [ {"role": "system", "content": "You are a helpful assistant who answers questions clearly and concisely"},
               {"role": "user", "content": user_question},
               ],
    max_tokens=100,)

print(response.choices[0].message.content)

print(f"Tokens used: {response.usage.total_tokens}")