from langchain_ollama import OllamaLLM

from app.api.config import LLM_MODEL, OLLAMA_HOST

llm = OllamaLLM(
    model=LLM_MODEL,
    base_url=OLLAMA_HOST,
)