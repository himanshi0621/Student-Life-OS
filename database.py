
import sqlite3

# Database file name
DB_NAME = "student_life.db"

def create_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    """)
    conn.commit()
    conn.close()


def add_subject(name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO subjects (name) VALUES (?)",
            (name,)
        )
        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()

def get_subjects():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM subjects")
    subjects = cursor.fetchall()

    conn.close()

    return subjects

def delete_subject(subject_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    try:
        cursor.execute(
            "DELETE FROM attendance WHERE subject_id = ?",
            (subject_id,)
        )

        cursor.execute(
            "DELETE FROM subjects WHERE id = ?",
            (subject_id,)
        )

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()

def create_attendance_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject_id INTEGER NOT NULL,
            date TEXT NOT NULL,
            status TEXT NOT NULL,
            FOREIGN KEY (subject_id) REFERENCES subjects(id)
        )
    """)

    conn.commit()
    conn.close()

def mark_attendance(subject_id, date, status):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO attendance (subject_id, date, status)
        VALUES (?, ?, ?)
    """, (subject_id, date, status))

    conn.commit()
    conn.close()

def get_attendance():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT attendance.id, subjects.name,
               attendance.date, attendance.status
        FROM attendance
        JOIN subjects
        ON attendance.subject_id = subjects.id
        ORDER BY attendance.date DESC
    """)

    records = cursor.fetchall()
    conn.close()

    return records

def get_attendance_summary():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            subjects.name,
            COUNT(attendance.id),
            SUM(
                CASE
                    WHEN attendance.status = 'Present' THEN 1
                    ELSE 0
                END
            )
        FROM subjects
        LEFT JOIN attendance
        ON subjects.id = attendance.subject_id
        GROUP BY subjects.id, subjects.name
    """)

    summary = cursor.fetchall()
    conn.close()

    return summary

def update_subject(subject_id, new_name):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    try:
        cursor.execute("""
            UPDATE subjects
            SET name = ?
            WHERE id = ?
        """, (new_name, subject_id))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()