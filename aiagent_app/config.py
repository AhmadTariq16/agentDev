import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
if GEMINI_API_KEY:
    print(f"✅ Key loaded! {GEMINI_API_KEY}")
else:
    print("❌ ERROR: GEMINI_API_KEY is None. Check your .env file location.")


