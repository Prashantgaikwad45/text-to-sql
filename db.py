import sqlite3

def init_db():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name TEXT,
        marks INTEGER,
        department TEXT
    )
    """)

    cursor.execute("DELETE FROM students")

    data = [
        (1, "Rahul", 85, "CS"),
        (2, "Amit", 72, "IT"),
        (3, "Sneha", 90, "CS"),
        (4, "Priya", 65, "EXTC")
    ]

    cursor.executemany("INSERT INTO students VALUES (?, ?, ?, ?)", data)

    conn.commit()
    conn.close()

def run_query(query):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute(query)
    result = cursor.fetchall()
    conn.close()
    return result