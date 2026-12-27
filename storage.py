
import sqlite3
import re

STUDENT_ID_PATTERN = re.compile(
    r"^\d{2}[A-Z0-9]{2}\d[A-Z]\d{2}[A-Z0-9]{2}$"
)


def is_valid_student_id(student_id):
    return isinstance(student_id, str) and bool(
        STUDENT_ID_PATTERN.fullmatch(student_id.strip())
    )


def initialize_database():
    connection = sqlite3.connect("students.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            marks REAL NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def add_student(student_id, student_name, student_marks):
    try:
        connection = sqlite3.connect("students.db")
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO students (id, name, marks)
            VALUES (?, ?, ?)
        """, (student_id, student_name, student_marks))

        connection.commit()
        return "Student Add Successfully"

    except sqlite3.IntegrityError:
        return "Student Already Exists"

    finally:
        connection.close()


def search_student(student_id):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM students
        WHERE id = ?
    """, (student_id,))

    student = cursor.fetchone()

    connection.close()

    return student


def update_marks(student_id, new_marks):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE students
        SET marks = ?
        WHERE id = ?
    """, (new_marks, student_id))

    connection.commit()

    rows_updated = cursor.rowcount

    connection.close()

    return rows_updated > 0


def delete_student(student_id):
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM students
        WHERE id = ?
    """, (student_id,))

    connection.commit()

    rows_deleted = cursor.rowcount

    connection.close()

    return rows_deleted > 0


def display_students():
    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    connection.close()

    return students
