
from sentence_transformers import SentenceTransformer



MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)


def generate_embeddings(chunks: list[str]) -> list[list[float]]:
    """
    Convert document chunks into numerical embedding vectors.
    """

    if not chunks:
        raise ValueError("Chunks cannot be empty.")

    embeddings = model.encode(
        chunks,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings.tolist()
