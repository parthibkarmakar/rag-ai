from functools import lru_cache
from langchain_chroma import Chroma
from app.embedding import get_embedding_model

DB_DIR = "chroma_db"


@lru_cache(maxsize=1)
def get_vector_store():
    embedding_model = get_embedding_model()

    vector_store = Chroma(
        collection_name="rag_documents",
        embedding_function=embedding_model,
        persist_directory=DB_DIR
    )

    return vector_store


def add_documents_to_vector_store(chunks, filename):
    vector_store = get_vector_store()

    metadatas = [
        {"source": filename, "chunk": index}
        for index in range(len(chunks))
    ]

    vector_store.add_texts(texts=chunks, metadatas=metadatas)

    return len(chunks)


def search_similar_documents(query, k=3):
    vector_store = get_vector_store()
    results = vector_store.similarity_search(query=query, k=k)

    return results