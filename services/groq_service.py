
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)

client = None

if GROQ_API_KEY:
    client = Groq(api_key=GROQ_API_KEY)


def generate_text(system_prompt, user_prompt):
    """
    Generate an AI response using the Groq API.
    """

    if client is None:
        return "Groq API key is missing. Please check your .env file."

    try:
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            temperature=0.7,
            max_tokens=2000
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Groq API error: {e}"
