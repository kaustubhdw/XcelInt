# model.py
import os
from dotenv import load_dotenv

# Your project used langchain_google_genai; if not available in env, model will raise
try:
    from langchain_google_genai import ChatGoogleGenerativeAI
except Exception:
    ChatGoogleGenerativeAI = None

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def model(prompt: str) -> str:
    """Call Gemini via langchain wrapper. Returns string or raises if not configured."""
    if ChatGoogleGenerativeAI is None:
        raise RuntimeError("langchain_google_genai not installed or not importable.")
    if not GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY not set in environment (.env).")

    try:
        client = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=GEMINI_API_KEY)
        response = client.invoke(prompt)
        # response.content is assumed from your previous code
        return response.content
    except Exception as e:
        # Surface a helpful error message instead of crashing silently
        raise RuntimeError(f"LLM call failed: {e}")
