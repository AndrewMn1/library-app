from database import connect

def add_book(book):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO books (title, author, pages) VALUES (?, ?, ?)",
        (book.title, book.author, int(book.pages))
    )

    conn.commit()
    conn.close()

def list_books():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    conn.close()
    return books

def delete_book(book_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))

    conn.commit()
    conn.close()