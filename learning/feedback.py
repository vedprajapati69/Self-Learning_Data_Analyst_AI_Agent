import sqlite3


DB = "database/learning.db"


def create_learning_database():

    connection = sqlite3.connect(DB)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS experiences (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            question TEXT,

            sql_query TEXT,

            answer TEXT,

            feedback TEXT,

            lesson TEXT,

            created_at
            TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()

    connection.close()

    def save_experience(
    question,
    sql_query,
    answer,
    feedback,
    lesson
):

     connection = sqlite3.connect(DB)

     cursor = connection.cursor()

     cursor.execute("""
        INSERT INTO experiences
        (
            question,
            sql_query,
            answer,
            feedback,
            lesson
        )

        VALUES (?, ?, ?, ?, ?)
    """, (
        question,
        sql_query,
        answer,
        feedback,
        lesson
    ))

    connection.commit()

    connection.close()