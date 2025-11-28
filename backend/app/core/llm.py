from langchain_ollama import ChatOllama
from app.core.config import settings

def get_llm(model_name: str = "llama3", temperature: float = 0):
    """
    Returns a configured ChatOllama instance.
    Ensure OLLAMA_BASE_URL is set in .env or config.
    """
    # For local development, we might need to adjust the base_url if running in docker vs host
    # But since we are running locally with venv now, localhost:11434 is fine.
    return ChatOllama(
        model=model_name,
        temperature=temperature,
        base_url="http://localhost:11434" 
    )
