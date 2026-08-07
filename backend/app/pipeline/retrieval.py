from app.pipeline.embedding import create_embeddings
from app.vectorstore.chroma import collection


def retrieve(query: str, top_k: int = 3):
    """
    Retrieve the most relevant chunks from ChromaDB.
    """

    query_embedding = create_embeddings([query])[0]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
    )

    return results
