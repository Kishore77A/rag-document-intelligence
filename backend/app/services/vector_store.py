
import chromadb


CHROMA_DB_PATH = "backend/chroma_db"


client = chromadb.PersistentClient(path=CHROMA_DB_PATH)


collection = client.get_or_create_collection(
    name="documents",
    metadata={"hnsw:space": "cosine"}
)


def store_chunks(
    chunks: list[str],
    embeddings: list[list[float]],
    file_id: str,
    filename: str
):
    if not chunks:
        raise ValueError("Chunks cannot be empty.")

    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count must match.")

    ids = [
        f"{file_id}_{index}"
        for index in range(len(chunks))
    ]

    metadatas = [
        {
            "file_id": file_id,
            "filename": filename,
            "chunk_index": index
        }
        for index in range(len(chunks))
    ]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return {
        "stored_chunks": len(chunks),
        "collection": collection.name
    }

def search_chunks(
    query_embedding: list[float],
    n_results: int = 3
):
    if not query_embedding:
        raise ValueError("Query embedding cannot be empty.")

    total_records = collection.count()

    if total_records == 0:
        return []

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(n_results, total_records),
        include=["documents", "metadatas", "distances"]
    )

    matches = []

    for i in range(len(results["ids"][0])):
        matches.append({
            "document": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i]
        })

    return matches

