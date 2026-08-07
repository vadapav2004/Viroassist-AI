import time

print("1. Starting...")

start = time.time()

from app.pipeline.retrieval import retrieve

print(f"2. Imported retrieval in {time.time() - start:.2f}s")

start = time.time()

print("3. Running retrieval...")

results = retrieve("What is the platelet count?")

print(f"4. Retrieval finished in {time.time() - start:.2f}s")

print(results)
