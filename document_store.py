
import sqlite3
import json

from embedding_generator import generate_embedding


DATABASE_NAME = "rag_database.db"


def store_chunk(document_name, page_number, chunk_index, chunk_text):
    """
    Generate embedding and store chunk with metadata in SQLite.
    """

    if not document_name:
        raise ValueError("Document name cannot be empty")

    if not chunk_text or not chunk_text.strip():
        raise ValueError("Chunk text cannot be empty")

    # Generate embedding
    embedding = generate_embedding(chunk_text)

    if len(embedding) != 768:
        raise ValueError("Unexpected embedding dimensions")

    # Convert vector into JSON string for SQLite storage
    embedding_json = json.dumps(embedding)

    # Connect to database
    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT INTO document_chunks (
                document_name,
                page_number,
                chunk_index,
                chunk_text,
                embedding
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            document_name,
            page_number,
            chunk_index,
            chunk_text,
            embedding_json
        ))

        connection.commit()

        print(f"Chunk {chunk_index} stored successfully!")

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_all_chunks():
    """Retrieve all stored chunks and metadata."""

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, document_name, page_number,
               chunk_index, chunk_text, embedding, created_at
        FROM document_chunks
        ORDER BY id
    """)

    records = cursor.fetchall()
    connection.close()

    return records


if __name__ == "__main__":

    sample_text = (
        "Machine Learning is a branch of Artificial Intelligence."
    )

    store_chunk(
        document_name="sample.pdf",
        page_number=1,
        chunk_index=1,
        chunk_text=sample_text
    )

    records = get_all_chunks()

    print("\nTotal stored records:", len(records))

    if records:
        record = records[-1]

        print("Document:", record[1])
        print("Page number:", record[2])
        print("Chunk index:", record[3])
        print("Chunk text:", record[4])
        print("Embedding dimensions:", len(json.loads(record[5])))
