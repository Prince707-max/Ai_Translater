from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

text = input("Enter text: ")
language = input("Translate to: ")

prompt = f"""
Translate the following text into {language}.

Text:
{text}

Only return the translated text.
"""

response = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt
)

print("\nTranslation:\n")
print(response.output_text)