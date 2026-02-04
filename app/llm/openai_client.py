from openai import OpenAI
from app.config import settings

client = OpenAI(api_key=settings.openai_api_key)

def chat(messages):
    response = client.chat.completions.create(
        model=settings.openai_model,
        messages=messages,
        temperature=0
    )
    return response.choices[0].message.content