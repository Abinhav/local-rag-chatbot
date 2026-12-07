
import sqlite3
import json
import math

from embedding_generator import generate_embedding

DATABASE_NAME = "rag_database.db"

SIMILARITY_THRESHOLD = 0.30


def cosine_similarity(vector_a, vector_b):
    if len(vector_a) != len(vector_b):
        raise ValueError("Vector dimensions must match")

    dot_product = sum(
        a * b for a, b in zip(vector_a, vector_b)
    )

    magnitude_a = math.sqrt(sum(a * a for a in vector_a))
    magnitude_b = math.sqrt(sum(b * b for b in vector_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot_product / (magnitude_a * magnitude_b)


def search_similar_chunks(question, top_k=3):
    if not question or not question.strip():
        raise ValueError("Question cannot be empty")

    question_embedding = generate_embedding(question)

    connection = sqlite3.connect(DATABASE_NAME)

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, document_name, page_number,
                   chunk_index, chunk_text, embedding
            FROM document_chunks
        """)

        records = cursor.fetchall()

    finally:
        connection.close()

    results = []

    for record in records:
        chunk_embedding = json.loads(record[5])

        score = cosine_similarity(
            question_embedding,
            chunk_embedding
        )

        if score >= SIMILARITY_THRESHOLD:
            results.append({
                "id": record[0],
                "document_name": record[1],
                "page_number": record[2],
                "chunk_index": record[3],
                "chunk_text": record[4],
                "similarity": score
            })

    results.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    return results[:top_k]


if __name__ == "__main__":

    question = "What machine learning experience is mentioned in the document?"

    search_results = search_similar_chunks(
        question,
        top_k=3
    )

    print("\nUser Question:", question)

    if not search_results:
        print("\nNo relevant information found in the document.")

    else:
        print("\nTop Relevant Chunks:")

        for index, result in enumerate(search_results, start=1):

            print(f"\nResult {index}")
            print("Document:", result["document_name"])
            print("Page:", result["page_number"])
            print("Chunk:", result["chunk_index"])
            print("Similarity:", round(result["similarity"], 4))
            print("Content:", result["chunk_text"])
