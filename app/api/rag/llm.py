from langchain_ollama import OllamaLLM

from app.api.config import LLM_MODEL

llm = OllamaLLM(
    model=LLM_MODEL
)