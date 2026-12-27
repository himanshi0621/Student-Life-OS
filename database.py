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

# Create Assignments Table

def create_assignments_table():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS assignments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            description TEXT,
            due_date TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Pending',
            FOREIGN KEY (subject_id) REFERENCES subjects(id)
        )
    """)

    conn.commit()
    conn.close()

# Add a New Assignment (With Duplicate Prevention)

def add_assignment(subject_id, title, description, due_date):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id FROM assignments
        WHERE subject_id = ?
        AND title = ?
        AND due_date = ?
    """, (subject_id, title, due_date))

    existing_assignment = cursor.fetchone()

    if existing_assignment:
        conn.close()
        return False

    cursor.execute("""
        INSERT INTO assignments
        (subject_id, title, description, due_date)
        VALUES (?, ?, ?, ?)
    """, (subject_id, title, description, due_date))

    conn.commit()
    conn.close()

    return True


# Get All Assignments

def get_assignments():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            assignments.id,
            subjects.name,
            assignments.title,
            assignments.description,
            assignments.due_date,
            assignments.status
        FROM assignments
        JOIN subjects
        ON assignments.subject_id = subjects.id
        ORDER BY assignments.due_date ASC
    """)

    assignments = cursor.fetchall()

    conn.close()

    return assignments


# Update Assignment Status

def update_assignment_status(assignment_id, new_status):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE assignments
        SET status = ?
        WHERE id = ?
    """, (new_status, assignment_id))

    conn.commit()
    conn.close()


# Delete an Assignment

def delete_assignment(assignment_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM assignments
        WHERE id = ?
    """, (assignment_id,))

    conn.commit()
    conn.close()


# Delete All Assignments

def delete_all_assignments():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM assignments")

    conn.commit()
    conn.close()
