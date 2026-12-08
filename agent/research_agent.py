
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)

SYSTEM_INSTRUCTION = """
You are an AI research assistant.

Your responsibilities:
1. Understand the user's research question.
2. Provide clear and technically accurate explanations.
3. Organize information logically.
4. Avoid making unsupported claims.
5. Clearly state when you are uncertain.
6. Use professional academic language.

Important:
You do not have web search capabilities yet.
Do not pretend that you have searched the internet.
"""

def ask_gemini(prompt):

    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt,
        system_instruction=SYSTEM_INSTRUCTION
    )

    return response.output_text
