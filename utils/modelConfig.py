import os
from config import LLM
from langchain_openrouter import ChatOpenRouter
from dotenv import load_dotenv

load_dotenv()

def get_model():
    return ChatOpenRouter(
        model=LLM,
        temperature=0,
        api_key=os.environ.get("OPENROUTER_API_KEY")
    )