import os
from dotenv import load_dotenv
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
print("Groq API:", "OK" if GROQ_API_KEY else "Missing")
print("Gemini API:", "OK" if GEMINI_API_KEY else "Missing")