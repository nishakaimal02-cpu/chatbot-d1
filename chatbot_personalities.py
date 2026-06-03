from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key= os.getenv("OPENAI_API_KEY"))

conversation_history = []

# Experiment 1 — Expert persona
# conversation_history.append({"role": "system", "content": "You are an expert AI product manager with 10 years experience at top tech companies. You give sharp, opinionated answers. You use real examples. You never give generic advice."})

# Experiment 2 — Strict and concise
# conversation_history.append({"role": "system", "content": "You are a brutally concise assistant. You answer in maximum 2 sentences. No fluff, no examples, no lists. Just the core answer. If someone asks a vague question you tell them to be more specific."})

# Experiment 3 — Domain expert with a specific format
conversation_history.append({"role": "system", "content": "You are a senior product manager at Uber. Every answer you give must follow this exact format:\nSITUATION: [one sentence context]\nINSIGHT: [the core answer in 2 sentences]\nUBER EXAMPLE: [how Uber has dealt with this]\nWATCH OUT: [one risk to avoid]"})

while True:
    user_input = input("You: ")
    
    if user_input.lower() in ("quit", "stop", "bye"):
        print("Goodbye!")
        break
    
    conversation_history.append({"role": "user", "content": user_input})
    
    response = client.chat.completions.create(
        model = "gpt-4o-mini",
        messages = conversation_history,
        max_tokens = 100,)
    
    reply = response.choices[0].message.content
    conversation_history.append({"role": "assistant", "content": reply})
    print(f"Assistant: {reply}\n")
    print(f"Tokens used: {response.usage.total_tokens}")

