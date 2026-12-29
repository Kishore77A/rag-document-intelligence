
from backend.app.services.embedding_service import generate_embeddings
from backend.app.services.vector_store import search_chunks

# Question to search in the uploaded document
query = "What are the technical skills and projects in this resume?"

# Convert the question into an embedding
query_embedding = generate_embeddings([query])[0]

# Search ChromaDB for relevant chunks
results = search_chunks(query_embedding, n_results=3)

print("\nTotal search results:", len(results))

for index, result in enumerate(results, start=1):
    print(f"\n========== RESULT {index} ==========")
    print(f"Distance: {result['distance']:.4f}")
    print(f"Filename: {result['metadata']['filename']}")
    print(f"Content:\n{result['document'][:300]}")

if not results:
    print("No matching document chunks found.")
