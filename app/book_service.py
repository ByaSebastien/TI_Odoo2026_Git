from app.book import Book

books = [
    Book("L'art de la guerre","Sun Tzu", 1),
    Book("Le Petit Prince", "Saint-Exupéry", 1943),
    Book("Message vrai des hommes", "Truc", 1943),
]

def get_books():
    return books

def add_book(book):
    books.append(book)

