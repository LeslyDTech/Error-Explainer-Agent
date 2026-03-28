from openai import AzureOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

ENDPOINT = os.getenv("ENDPOINT")
API_KEY = os.getenv("API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")


def ask_ai(bug_text):
    """ Sends the bug to GitHub Models and returns the explanation."""
    
    
    client = AzureOpenAI(
        azure_endpoint=ENDPOINT,
        api_key=API_KEY,
        api_version="2024-12-01-preview",

    )
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful coding teacher. When given a bug or error, explain:\n"

                    "🐛 What the error means.\n"
                    "💡Why it might be happening.\n"
                    "🔧How to fix it.\n"
                    "🎓What to learn from this\n"
                    "Keep it simple and friendly."
                )

            },
            {"role": "user", "content": bug_text}
        ],
        max_tokens=500,

    )

    return response.choices[0].message.content


