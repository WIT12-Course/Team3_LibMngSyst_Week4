from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.book import Book


class User:
    """Represents a library user who can borrow and return books."""

    def __init__(self, name: str, password: str, borrowed_books: list[str] | None = None):
        cleaned_name = name.strip() if isinstance(name, str) else ""
        if not cleaned_name:
            raise ValueError("User name cannot be empty.")
        self.name = cleaned_name
        self.password = password
        self.borrowed_books: list[str] = list(borrowed_books) if borrowed_books else []

    def check_password(self, password: str) -> bool:
        """Verify whether the given password matches the user's password."""
        return self.password == password

    def borrow_book(self, book: Book) -> bool:
        """Borrow a book if it is available and not already in the user's list."""
        title = getattr(book, "title", str(book))
        if getattr(book, "is_borrowed", False) or title in self.borrowed_books:
            print(f"{self.name} cannot borrow {title} because it is already borrowed.")
            return False

        if not book.borrow(self):
            return False

        if title not in self.borrowed_books:
            self.borrowed_books.append(title)
        return True

    def return_book(self, book: Book) -> bool:
        """Return a borrowed book and remove its title from the user's list."""
        title = getattr(book, "title", str(book))
        if title not in self.borrowed_books:
            print(f"{self.name} has not borrowed {title}.")
            return False

        if not book.return_book():
            return False

        self.borrowed_books.remove(title)
        return True

    def show_borrowed_books(self) -> list[str]:
        """Return a copy of the titles currently borrowed by the user."""
        return list(self.borrowed_books)

    def print_borrowed_books(self) -> None:
        """Print the titles currently borrowed by the user."""
        if not self.borrowed_books:
            print(f"{self.name} has not borrowed any books.")
            return

        print(f"'{self.name}' has borrowed the following books:\n")
        print(f"{'No.':<4} {'Title'}")
        for index, title in enumerate(self.borrowed_books, start=1):
            print(f"{index:<4} {title}")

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