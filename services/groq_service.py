
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def get_config(name, default=None):
    value = os.getenv(name)

    if value:
        return value

    try:
        return st.secrets.get(name, default)
    except Exception:
        return default


GROQ_API_KEY = get_config("GROQ_API_KEY")
GROQ_MODEL = get_config(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)

client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None


def generate_text(system_prompt, user_prompt):

    if client is None:
        return "Groq API key is missing. Please configure it."

    try:
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=2000
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Groq API error: {e}"
