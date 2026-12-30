import os
from dotenv import load_dotenv

from google import genai

# Load variables from .env file
load_dotenv()

#Retrieve the API key 
api_key = os.getenv("GEMINI_API_KEY")

#initializing the client with the API key
client = genai.Client(api_key=api_key)

prompt = input("Enter your prompt: ")

response = client.models.generate_content(
    model="gemini-3.6-flash",
    contents=prompt
)

# print("Prompt: ", prompt)
print("----------")
print("Response: ", response.text)