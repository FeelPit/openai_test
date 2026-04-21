from openai import OpenAI
from langchain_core.embeddings import Embeddings

from app.core.config import settings

client = OpenAI(api_key=settings.openai_api_key)


class EmbeddingService:
    def get_embedding(self, text: str) -> list[float]:
        response = client.embeddings.create(
            model="text-embedding-3-small",
            input=text,
        )
        return response.data[0].embedding


embedding_service = EmbeddingService()


class LangChainEmbeddings(Embeddings):
    """Обёртка под интерфейс LangChain для FAISS и др."""

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [embedding_service.get_embedding(t) for t in texts]

    def embed_query(self, text: str) -> list[float]:
        return embedding_service.get_embedding(text)


langchain_embeddings = LangChainEmbeddings()