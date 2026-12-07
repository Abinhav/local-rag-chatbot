
import requests


OLLAMA_URL = "http://localhost:11434/api/embed"
MODEL_NAME = "embeddinggemma"


def generate_embedding(text):
    if not text or not text.strip():
        raise ValueError("Text cannot be empty")

    payload = {
        "model": MODEL_NAME,
        "input": text
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    embedding = result["embeddings"][0]

    return embedding


if __name__ == "__main__":
    sample_text = "Machine Learning is a branch of Artificial Intelligence."

    vector = generate_embedding(sample_text)

    print("Embedding generated successfully!")
    print("Vector dimensions:", len(vector))
    print("First 10 values:", vector[:10])
