
import sqlite3

connection = sqlite3.connect("rag_database.db")
cursor = connection.cursor()

cursor.execute("""
SELECT name
FROM sqlite_master
WHERE type = 'table'
""")

tables = cursor.fetchall()

print("Database verification successful!")
print("Available tables:")

for table in tables:
    print(table[0])

cursor.execute("PRAGMA table_info(document_chunks)")
columns = cursor.fetchall()

print("\nTable columns:")

for column in columns:
    print(column[1], "-", column[2])

connection.close()
