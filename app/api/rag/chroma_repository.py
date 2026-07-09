from app.api.rag.chroma_client import collection


class ChromaRepository:

    def add_chunks(
        self,
        ids,
        embeddings,
        documents,
        metadatas
    ):
        collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas
        )

    def search(
        self,
        query_embedding,
        top_k
    ):
        return collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

    def count(self):
        return collection.count()