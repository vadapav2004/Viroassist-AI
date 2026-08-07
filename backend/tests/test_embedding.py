from app.pipeline.embedding import create_embeddings

chunks = [
    "Patient has fever and cough.",
    "NS1 antigen is positive.",
    "Platelet count is 85,000."
]

embeddings = create_embeddings(chunks)

print(f"Chunks: {len(chunks)}")
print(f"Embeddings: {len(embeddings)}")
print(f"Vector dimension: {len(embeddings[0])}")
