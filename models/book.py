class Book:
    def __init__(self, title: str, author: str, publication_year: int, 
                 isborrowed: bool, borrowed_by: str = None):
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self.isborrowed = isborrowed
        self.borrowed_by = borrowed_by
    def show_info(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Publication Year: {self.publication_year}")
        print(f"Is Borrowed: {self.isborrowed}")
        if self.isborrowed:
            print(f"Borrowed By: {self.borrowed_by}")
    def borrow(self, user: str):
        """"
        Borrow the book if it is not already borrowed.
        """

        if not user:
            print("User name cannot be empty.")
            return
        
        if not self.isborrowed:
            self.isborrowed = True
            self.borrowed_by = user
            print(f"{self.title} has been borrowed by {user}.")
        else:
            print(f"{self.title} is already borrowed by {self.borrowed_by}.")
    def return_book(self):
        if self.isborrowed:
            print(f"{self.title} has been returned by {self.borrowed_by}.")
            self.isborrowed = False
            self.borrowed_by = None
        else:
            print(f"{self.title} is not currently borrowed.")
    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "publication_year": self.publication_year,
            "isborrowed": self.isborrowed,
            "borrowed_by": self.borrowed_by
        }
class Novel(Book):
    def __init__(self, title: str, author: str, publication_year: int, 
                 isborrowed: bool, borrowed_by: str = None, genre: str = None):
        super().__init__(title, author, publication_year, isborrowed, borrowed_by)
        self.genre = genre
    def show_info(self):
        super().show_info()
        print(f"Genre: {self.genre}")
    def to_dict(self):
        data = super().to_dict()
        data["genre"] = self.genre
        return data
class Magazine(Book):
    def __init__(self, title: str, author: str, publication_year: int, 
                 isborrowed: bool, borrowed_by: str = None, 
                 issue: int = None):
        super().__init__(title, author, publication_year, isborrowed, borrowed_by)
        self.issue = issue
    def show_info(self):
        super().show_info()
        print(f"Issue Number: {self.issue}")
    def to_dict(self):
        data = super().to_dict()
        data["issue"] = self.issue
        return data
