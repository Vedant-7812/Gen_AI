from dotenv import load_dotenv
import os

load_dotenv()

groq_key = os.getenv("GROQ_API_KEY")
mistral_key = os.getenv("MISTRAL_API_KEY")

if groq_key:
    print("GROQ_API_KEY loaded successfully.")
else:
    print("GROQ_API_KEY is missing.")

if mistral_key:
    print("MISTRAL_API_KEY loaded successfully.")
else:
    print("MISTRAL_API_KEY is missing.")

