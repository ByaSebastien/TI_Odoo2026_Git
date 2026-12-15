from models.book import Book

def main():
    book = Book("L'art de la guerre","Sun Tzu", 1, "")
    book.author = ""
    book.release_year = 2020
    print(book)

if __name__ == "__main__":
    main()