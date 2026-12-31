import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

from google import genai

client = genai.Client(api_key=api_key)

interaction = client.interactions.create(
    model = "gemini-3.5-flash",
    input = "Tell me a short story about gemini ai and google. Output should be withing 20 words"
)

print(interaction.output_text)