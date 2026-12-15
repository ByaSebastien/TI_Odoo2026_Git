from app.book_service import get_books, add_book, remove_book
from app.book import Book


def main():
    books = get_books()
    add_book(Book("a","b",1))
    for book in books:
        print(book)
    remove_book("a")
    books = get_books()
    for book in books:
        print(book)

if __name__ == "__main__":
    main()