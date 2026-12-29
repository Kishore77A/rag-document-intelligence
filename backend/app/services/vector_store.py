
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
