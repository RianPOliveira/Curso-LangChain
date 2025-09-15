import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

response = client.models.generate_content(
    model="gemini-2.5-pro", contents="Como posso ser um bom dev de software?"
)

print(response.text)
