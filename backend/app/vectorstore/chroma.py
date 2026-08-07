import chromadb

client = chromadb.PersistentClient(path="vector_db")

collection = client.get_or_create_collection(
    name="medical_documents"
)


def store_document(
    document_id: str,
    chunks: list[str],
    embeddings: list[list[float]]
):
    """
    Store document chunks and embeddings.
    """

    ids = [
        f"{document_id}_{i}"
        for i in range(len(chunks))
    ]

    metadatas = [
        {
            "document_id": document_id,
            "chunk": i,
        }
        for i in range(len(chunks))
    ]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas,
    )
