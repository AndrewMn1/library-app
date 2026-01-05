from database import create_tables
from models.book import Book
from services.book_service import add_book, list_books, delete_book

create_tables()

while True:
    print("\n Library")
    print("1. Add Book")
    print("2. List Books")
    print("3. Delete Book")
    print("0. Quit")

    option = input("Enter your choice: ")

    if option == "1":
        print("New Book")
        title = input("Title: ")
        author = input("Author: ")
        pages = int(input("Pages: "))

        book = Book(title, author, pages)
        add_book(book)
        print("Book Added Successfully!")

    elif option == "2":
        books = list_books()
        for b in books:
            print(b)

    elif option == "3":
        book_id = input("Enter the Book ID: ")
        delete_book(book_id)
        print("Book Deleted Successfully!")

    elif option == "0":
        break

    else:
        print("Invalid Option, Please Try Again.")