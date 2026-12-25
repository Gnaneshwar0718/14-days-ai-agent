
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq

def get_llm(temperature=0.3):
    env_path = Path(__file__).resolve().parents[1] / ".env"
    load_dotenv(env_path)

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found in daily/.env")

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=temperature,
        api_key=api_key
    )

    return llm
