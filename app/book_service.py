from app.book import Book

books = [
    Book("L'art de la guerre","Sun Tzu", 1),
    Book("Le Petit Prince", "Saint-Exupéry", 1943),
    Book("Message vrai des hommes", "Truc", 1943),
]

def get_books():
    return books

def get_book_by_title(book_title):
    return [book for book in get_books() if book.title == book_title]

def add_book(book):
    books.append(book)

def remove_book(book_title):
    b = [book for book in books if book.title == book_title]
    if b:
        books.remove(b[0])

def update(b: Book):
    book = [books for books in get_books() if books.title == b.title][0]

    book.title = b.title
    book.author = b.author
    book.release_year = b.release_year
    
def truc():
    print("Truc")
