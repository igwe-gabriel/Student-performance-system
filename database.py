import sqlite3
import pandas as pd

DATABASE = "school.db"


def connect():
    return sqlite3.connect(DATABASE)


def initialize_database():

    connection = connect()
    cursor = connection.cursor()

    # Students table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            class_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        )
    """)

    # Examination results table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            subject TEXT NOT NULL,
            score REAL NOT NULL CHECK(score >= 0 AND score <= 100),
            term TEXT NOT NULL,

            FOREIGN KEY(student_id)
            REFERENCES students(id),

            UNIQUE(student_id, subject, term)
        )
    """)

    connection.commit()
    connection.close()


def add_student(name, class_name, email):

    connection = connect()

    try:
        connection.execute("""
            INSERT INTO students
            (full_name, class_name, email)
            VALUES (?, ?, ?)
        """, (name, class_name, email))

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


def add_result(student_id, subject, score, term):

    connection = connect()

    try:
        connection.execute("""
            INSERT INTO results
            (student_id, subject, score, term)
            VALUES (?, ?, ?, ?)
        """, (student_id, subject, score, term))

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


def get_students():

    connection = connect()

    students = pd.read_sql_query(
        "SELECT * FROM students ORDER BY full_name",
        connection
    )

    connection.close()

    return students


def get_results():

    connection = connect()

    results = pd.read_sql_query("""
        SELECT
            students.id AS student_id,
            students.full_name,
            students.class_name,
            results.subject,
            results.score,
            results.term

        FROM results

        JOIN students
        ON results.student_id = students.id

        ORDER BY students.full_name
    """, connection)

    connection.close()

    return results