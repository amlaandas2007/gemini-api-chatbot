import os
from dotenv import load_dotenv

from google import genai

from google.genai import types
from PIL import Image

# Load variables from .env file
load_dotenv()

#Retrieve the API key 
api_key = os.getenv("GEMINI_API_KEY")

#initializing the client with the API key
client = genai.Client(api_key=api_key)

# prompt = input("Enter your prompt: ")

image = Image.open("images/cat.jpg")

response = client.models.generate_content_stream(    # generate_content_stream method is used to generate content in a streaming manner, so that is useful for large content generation
    model="gemini-3.6-flash",
    contents=[image, "Tell me about this image"],       #Multimodal behaviour, both image and text as input
    config = types.GenerateContentConfig(
        system_instruction = "Respose should be in 1000 words,be funny",
        temperature = 0.1     #Level of creativity 0 means low creativity and 1 means high

    )
)

for chunk in response:
    print(chunk.text, end="---\n---")

# print("Prompt: ", prompt)
# print("----------")
# print("Response: ", response.text)