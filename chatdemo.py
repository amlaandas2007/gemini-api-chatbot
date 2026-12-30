import os
from dotenv import load_dotenv

from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

print("Chat starts here.... to exit type 'exit'")
chat = []       # To store the chat history 

userinput = input("User: ")

while userinput.lower() != "exit":
    chat.append("User: " + userinput)
    systemoutput = client.models.generate_content(
        contents=userinput,
        model="gemini-3.6-flash",
        config = types.GenerateContentConfig(
            system_instruction = "Answer in one line, within 50 characters"
        )
    )
    chat.append("Bot: " + systemoutput.text)
    print("Bot : ", systemoutput.text)
    userinput = input("User: ")