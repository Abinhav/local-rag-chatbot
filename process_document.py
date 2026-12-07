
import sqlite3

from pdf_extractor import extract_pdf_text
from text_processor import clean_text
from text_chunker import split_text
from embedding_generator import generate_embedding


DATABASE_NAME = "rag_database.db"


def process_document(pdf_path):
    print("\nStarting document processing...")

    # Step 1: Extract PDF text
    document = extract_pdf_text(pdf_path)

    document_name = document["document_name"]
    pages = document["pages"]

    print("Document:", document_name)
    print("Total pages:", document["total_pages"])

    all_chunks = []

    # Step 2: Process each page separately
    for page in pages:

        page_number = page["page_number"]

        # Clean extracted text
        cleaned_text = clean_text(page["text"])

        if not cleaned_text:
            continue

        # Split page text into chunks
        chunks = split_text(
            cleaned_text,
            chunk_size=500,
            overlap=100
        )

        for chunk_index, chunk_text in enumerate(chunks, start=1):

            all_chunks.append({
                "document_name": document_name,
                "page_number": page_number,
                "chunk_index": chunk_index,
                "chunk_text": chunk_text
            })

    if not all_chunks:
        raise ValueError("No readable text found in the PDF")

    print("Total chunks created:", len(all_chunks))

    # Step 3: Generate embeddings
    records = []

    for index, chunk in enumerate(all_chunks, start=1):

        embedding = generate_embedding(chunk["chunk_text"])

        if len(embedding) != 768:
            raise ValueError("Unexpected embedding dimensions")

        records.append((
            chunk["document_name"],
            chunk["page_number"],
            chunk["chunk_index"],
            chunk["chunk_text"],
            __import__("json").dumps(embedding)
        ))

        print(f"Embedding generated: {index}/{len(all_chunks)}")

    # Step 4: Store everything in one database transaction
    connection = sqlite3.connect(DATABASE_NAME)

    try:
        cursor = connection.cursor()

        # Remove old records for this PDF to prevent duplicates
        cursor.execute(
            "DELETE FROM document_chunks WHERE document_name = ?",
            (document_name,)
        )

        cursor.executemany("""
            INSERT INTO document_chunks (
                document_name,
                page_number,
                chunk_index,
                chunk_text,
                embedding
            )
            VALUES (?, ?, ?, ?, ?)
        """, records)

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()

    print("\nDocument processed successfully!")
    print("Document:", document_name)
    print("Chunks stored:", len(records))


if __name__ == "__main__":

    pdf_path = "sample.pdf"

    process_document(pdf_path)
