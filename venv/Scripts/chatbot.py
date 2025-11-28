import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

messages = [{"role": "system", "content": "You are a helpful AI chatbot."}]

print("🤖 Groq Chatbot Started! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Bot: Goodbye!")
        break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=messages
    )

    bot_response = response.choices[0].message.content
    print(f"Bot: {bot_response}\n")

    messages.append({"role": "assistant", "content": bot_response})

