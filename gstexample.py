import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

from google import genai
from google.genai import types

client = genai.Client(api_key=api_key)

grounding_tool = types.Tool(
    google_search = types.GoogleSearch()
)

response = client.models.generate_content(
    model = "gemini-3.8-flash",
    contents="Who won euro cup 2024?",
    config = types.GenerateContentConfig(
        tools=[grounding_tool]
    )
)

print(response.text)