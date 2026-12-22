from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.book import Book

class User:
    """Represents a library user who can borrow and return books."""

    def __init__(self, name: str,  password: str, borrowed_books: list[str] | None = None):
        self.name = name.strip()  # Remove leading/trailing whitespace from the name
        self.password = password
        self.borrowed_books: list[str] = list(borrowed_books) if borrowed_books else []
    
    def check_password(self, password: str) -> bool:
        """Verify whether the given password matches the user's password."""
        return self.password == password
    
    def borrow_book(self, book: Book) -> bool:
        """Borrow a book if it is available and not already in the user's list."""
        if book.is_borrowed or book.title in self.borrowed_books:
            print(f"{self.name} cannot borrow {book.title} because it is already borrowed.")
            return False

        if not book.borrow(self):
            return False

        self.borrowed_books.append(book.title)
        return True

    def return_book(self, book):
        if not self.name:
            print("User name cannot be empty.")
            return
        if book in self.borrowed_books:
            book.return_book()
            self.borrowed_books.remove(book)
        else:
            print(f"{self.name} has not borrowed {book.title}.")

    def show_borrowed_books(self) -> list[str]:
        """Return a copy of the titles currently borrowed by the user."""
        return list(self.borrowed_books)
    
    def print_borrowed_books(self):
        if not self.borrowed_books:
            print(f"{self.name} has not borrowed any books.")
        else:
            print(f"'{self.name}' has borrowed the following books:\n")
            print(f"{'No.':<3} {'Title':<25} {'Author'}")
            for book in self.borrowed_books:
                print(f"{book.index + 1:<3}. {book.title:<25} by {book.author}")
    
    def to_dict(self) -> dict:
        """Serialize the user object to a dictionary for JSON storage."""
        return {
            "name": self.name,
            "password": self.password,
            "borrowed_books": list(self.borrowed_books),
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> User:
        """Create a User instance from a dictionary."""
        return cls(
            name=data["name"],
            password=data["password"],
            borrowed_books=data.get("borrowed_books", []),
        )