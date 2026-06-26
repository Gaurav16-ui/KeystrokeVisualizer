"""
database.py
Database Manager for Keystroke Event Visualizer
"""

import sqlite3
import os
from datetime import datetime

DB_FOLDER = "database"
DB_NAME = "keystrokes.db"
DB_PATH = os.path.join(DB_FOLDER, DB_NAME)


def create_database():

    os.makedirs(DB_FOLDER, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS keystrokes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        key_name TEXT NOT NULL,
        event_time TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()


def save_keystroke(key_name):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO keystrokes
    (
        key_name,
        event_time
    )
    VALUES (?, ?)
    """,
    (
        key_name,
        datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    ))

    conn.commit()
    conn.close()


def get_all_keystrokes():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM keystrokes
    ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data


def get_total_keystrokes():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT COUNT(*)
    FROM keystrokes
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total


def search_key(key):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM keystrokes
    WHERE key_name LIKE ?
    """,
    (f"%{key}%",)
    )

    result = cursor.fetchall()

    conn.close()

    return result


def delete_history():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM keystrokes
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":

    create_database()

    print("Database Created Successfully")

    save_keystroke("A")
    save_keystroke("ENTER")

    print("Sample Data Inserted")

    print(
        "Total Keystrokes:",
        get_total_keystrokes()
    )

    for row in get_all_keystrokes():
        print(row)