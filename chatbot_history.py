from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key= os.getenv("OPENAI_API_KEY"))

conversation_history = []

conversation_history.append({"role": "system", "content": "You are a helpful assistant who answers questions clearly and concisely."})

while True:
    user_input = input("You: ")
    
    if user_input.lower() in ("quit", "stop", "bye"):
        print("Goodbye!")
        break
    
    conversation_history.append({"role": "user", "content": user_input})
    
    response = client.chat.completions.create(
        model = "gpt-4o-mini",
        messages = conversation_history,
        max_tokens = 500,)
    
    reply = response.choices[0].message.content
    conversation_history.append({"role": "assistant", "content": reply})
    print(f"Assistant: {reply}\n")
    print(f"Tokens used: {response.usage.total_tokens}")

