"""Small SQLite task manager. Run: python task_manager.py"""

import sqlite3
from pathlib import Path

DATABASE = Path(__file__).with_name("tasks.db")


def connect():
    connection = sqlite3.connect(DATABASE)
    connection.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done INTEGER NOT NULL DEFAULT 0
        )
    """)
    return connection


def add_task(connection, title):
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty.")
    connection.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
    connection.commit()


def list_tasks(connection):
    return connection.execute(
        "SELECT id, title, done FROM tasks ORDER BY id"
    ).fetchall()


def complete_task(connection, task_id):
    cursor = connection.execute(
        "UPDATE tasks SET done = 1 WHERE id = ?", (task_id,)
    )
    connection.commit()
    return cursor.rowcount > 0


def main():
    with connect() as connection:
        while True:
            print("\n1. List  2. Add  3. Complete  4. Quit")
            choice = input("Choose: ").strip()
            if choice == "1":
                for task_id, title, done in list_tasks(connection):
                    status = "done" if done else "open"
                    print(f"{task_id}. [{status}] {title}")
            elif choice == "2":
                try:
                    add_task(connection, input("Task: "))
                    print("Task saved.")
                except ValueError as error:
                    print(error)
            elif choice == "3":
                try:
                    task_id = int(input("Task ID: "))
                    if complete_task(connection, task_id):
                        print("Task completed.")
                    else:
                        print("No task with that ID.")
                except ValueError:
                    print("Enter a valid whole-number ID.")
            elif choice == "4":
                break
            else:
                print("Choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
