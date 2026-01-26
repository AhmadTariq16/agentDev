import os
from google import genai

# Setup the client
# Ensure your GEMINI_API_KEY is in your environment variables
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

def ask_gemini(prompt: str) -> str:
    """Sends a direct prompt to Gemini and returns the text response."""
    try:
        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=prompt
        )
        return response.text
    except Exception as e:
        return f"Error calling Gemini: {str(e)}"