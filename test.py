from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()
client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Say hello from Apex Jiu Jitsu"}]
)

print(response.choices[0].message.content)