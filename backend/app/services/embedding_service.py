from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)


def generate_embedding(text: str):
    return model.encode(
        text,
        convert_to_numpy=True,
        normalize_embeddings=True
    )


def generate_embeddings(texts: list[str]):
    return model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )