import chromadb
from langchain_ollama import OllamaLLM

print("✅ ChromaDB version:", chromadb.__version__)
print("✅ LangChain-Ollama importé avec succès")

# Test de connexion à Ollama
llm = OllamaLLM(model="qwen3:1.7b")
response = llm.invoke("Réponds en une phrase : qu'est-ce qu'un RAG ?")
print("✅ qwen3:1.7b répond :", response)
