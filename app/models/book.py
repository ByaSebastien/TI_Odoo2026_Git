class Book:

    def __init__(self, title, author, release_year,truc):
        self.title = title
        self.author = author
        self.release_year = release_year
        self.truc = truc

    def __str__(self):
        return f"{self.title} by {self.author}"
