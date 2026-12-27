import sqlite3


def get_connection():
    connection = sqlite3.connect("library.db")
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER NOT NULL,
            genre TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def get_books():
    connection = get_connection()

    books = connection.execute(
        "SELECT * FROM books"
    ).fetchall()

    connection.close()

    return books


def add_book(title, author, year, genre):
    connection = get_connection()

    connection.execute("""
        INSERT INTO books (title, author, year, genre)
        VALUES (?, ?, ?, ?)
    """, (title, author, year, genre))

    connection.commit()
    connection.close()


def get_book(book_id):
    connection = get_connection()

    book = connection.execute(
        "SELECT * FROM books WHERE id = ?",
        (book_id,)
    ).fetchone()

    connection.close()

    return book


def update_book(book_id, title, author, year, genre):
    connection = get_connection()

    connection.execute("""
        UPDATE books
        SET title = ?, author = ?, year = ?, genre = ?
        WHERE id = ?
    """, (title, author, year, genre, book_id))

    connection.commit()
    connection.close()


def delete_book(book_id):
    connection = get_connection()

    connection.execute(
        "DELETE FROM books WHERE id = ?",
        (book_id,)
    )

    connection.commit()
    connection.close()