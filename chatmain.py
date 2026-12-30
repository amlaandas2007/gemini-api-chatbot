import os
from dotenv import load_dotenv

from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)
chat = client.chats.create(model="gemini-3.6-flash")   #to remember the chat      internally it uses the generate_content method

print("Chat starts here.... to exit type 'exit'")
userinput = input("User: ")

while userinput!='exit':
    response = chat.send_message(userinput)
    # print("Bot: ", response.text)
    userinput = input("User: ")

for message in chat.get_history():
    print(f"role - {message.role}")
    print(message.parts[0].text)