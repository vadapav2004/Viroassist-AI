from app.services.chunk_service import chunk_text

text = """
This is a sample medical report.
""" * 200

chunks = chunk_text(text)

print(f"Total chunks: {len(chunks)}")

print("\nFirst Chunk:\n")
print(chunks[0])
