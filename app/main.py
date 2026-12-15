from app.book_service import get_books, add_book, remove_book, get_book_by_title, update
from app.book import Book


def main():
    books = get_books()
    add_book(Book("a","b",1))
    for book in books:
        print(book)
    books = get_book_by_title("a")
    for book in books:
        print(book)
       
    # remove_book("a")
    # books = get_books()
    # for book in books:
    #     print(book)

    update(Book("a","toto",1))

    books = get_books()
    for book in books:
        print(book)

if __name__ == "__main__":
    main()