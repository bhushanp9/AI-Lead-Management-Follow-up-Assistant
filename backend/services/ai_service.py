
import os

from dotenv import load_dotenv
from google import genai

# Load environment variables from project root
load_dotenv()

# Gemini model configuration
MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)


def get_ai_client():
    """
    Initialize Google Gemini client.
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY is missing. Check your .env file."
        )

    return genai.Client(api_key=api_key)


def generate_ai_response(
    instructions: str,
    user_input: str
) -> str:
    """
    Generate AI response using Gemini.
    """

    client = get_ai_client()

    response = client.models.generate_content(
        model=MODEL,
        contents=user_input,
        config={
            "system_instruction": instructions
        }
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text
