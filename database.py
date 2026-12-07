
import sqlite3

DATABASE_NAME = "rag_database.db"


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def create_database():
    connection = get_connection()
    cursor = connection.cursor()

    # Create table if it does not exist
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS document_chunks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            document_name TEXT NOT NULL,
            page_number INTEGER,
            chunk_index INTEGER,
            chunk_text TEXT NOT NULL,
            embedding TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Check existing columns
    cursor.execute("PRAGMA table_info(document_chunks)")
    existing_columns = [
        column[1] for column in cursor.fetchall()
    ]

    # Add missing columns without deleting existing data
    if "page_number" not in existing_columns:
        cursor.execute("""
            ALTER TABLE document_chunks
            ADD COLUMN page_number INTEGER
        """)

    if "chunk_index" not in existing_columns:
        cursor.execute("""
            ALTER TABLE document_chunks
            ADD COLUMN chunk_index INTEGER
        """)

    if "created_at" not in existing_columns:
        cursor.execute("""
            ALTER TABLE document_chunks
            ADD COLUMN created_at TIMESTAMP
            DEFAULT CURRENT_TIMESTAMP
        """)

    connection.commit()
    connection.close()

    print("Database created/updated successfully!")
    print("Table: document_chunks")


if __name__ == "__main__":
    create_database()
