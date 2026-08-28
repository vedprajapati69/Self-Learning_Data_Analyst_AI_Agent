import os
import sqlite3


BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DB_PATH = os.path.join(
    BASE_DIR,
    "database",
    "learning.db"
)


def get_recent_lessons(limit=10):

    connection = sqlite3.connect(DB_PATH)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT question, lesson
        FROM experiences
        WHERE lesson IS NOT NULL
        ORDER BY created_at DESC
        LIMIT ?
    """, (limit,))

    rows = cursor.fetchall()

    connection.close()

    if not rows:
        return "No previous lessons available."

    lessons = []

    for question, lesson in rows:

        lessons.append(
            f"Previous question: {question}\n"
            f"Lesson: {lesson}"
        )

    return "\n\n".join(lessons)