from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.book import Book


class User:
    """Represents a library user who can borrow and return books."""

    def __init__(
        self,
        name: str,
        password: str,
        borrowed_books: list[dict[str, str] | tuple[str, str] | str] | None = None,
    ):
        cleaned_name = name.strip() if isinstance(name, str) else ""
        if not cleaned_name:
            raise ValueError("User name cannot be empty.")
        self.name = cleaned_name
        self.password = password
        self.borrowed_books: list[dict[str, str]] = [
            self._normalize_entry(item) for item in (borrowed_books or [])
        ]

    @staticmethod
    def _normalize_entry(item: dict[str, str] | tuple[str, str] | str) -> dict[str, str]:
        if isinstance(item, dict):
            title = str(item.get("title", "")).strip()
            author = str(item.get("author", "")).strip()
            return {"title": title, "author": author}
        if isinstance(item, (tuple, list)) and len(item) >= 2:
            return {"title": str(item[0]).strip(), "author": str(item[1]).strip()}
        return {"title": str(item).strip(), "author": ""}

    @staticmethod
    def _book_key(book: Book) -> tuple[str, str]:
        title = str(getattr(book, "title", book)).strip()
        author = str(getattr(book, "author", "")).strip()
        return (title.lower(), author.lower())

    def _entry_key(self, entry: dict[str, str]) -> tuple[str, str]:
        return (entry.get("title", "").lower(), entry.get("author", "").lower())

    def check_password(self, password: str) -> bool:
        """Verify whether the given password matches the user's password."""
        return self.password == password

    def borrow_book(self, book: Book) -> bool:
        """Borrow a book if it is available and not already in the user's list."""
        title = str(getattr(book, "title", book)).strip()
        author = str(getattr(book, "author", "")).strip()
        target_key = self._book_key(book)

        already_borrowed = any(self._entry_key(entry) == target_key for entry in self.borrowed_books)
        if getattr(book, "is_borrowed", False) or already_borrowed:
            label = f"{title} ({author})" if author else title
            print(f"{self.name} cannot borrow {label} because it is already borrowed.")
            return False

        if not book.borrow(self):
            return False

        self.borrowed_books.append({"title": title, "author": author})
        return True

    def return_book(self, book: Book) -> bool:
        """Return a borrowed book and remove it from the user's list."""
        title = str(getattr(book, "title", book)).strip()
        author = str(getattr(book, "author", "")).strip()
        target_key = self._book_key(book)

        match_index = next(
            (i for i, entry in enumerate(self.borrowed_books) if self._entry_key(entry) == target_key),
            None,
        )
        if match_index is None:
            label = f"{title} ({author})" if author else title
            print(f"{self.name} has not borrowed {label}.")
            return False

        if not book.return_book():
            return False

        self.borrowed_books.pop(match_index)
        return True

    def show_borrowed_books(self) -> list[dict[str, str]]:
        """Return a copy of the books currently borrowed by the user."""
        return [dict(entry) for entry in self.borrowed_books]

    def print_borrowed_books(self) -> None:
        """Print the books currently borrowed by the user."""
        if not self.borrowed_books:
            print(f"{self.name} has not borrowed any books.")
            return

        print(f"'{self.name}' has borrowed the following books:\n")
        print(f"{'No.':<4} {'Title':<30} {'Author'}")
        for index, entry in enumerate(self.borrowed_books, start=1):
            title = entry.get("title", "")
            author = entry.get("author", "")
            print(f"{index:<4} {title:<30} {author}")

    def to_dict(self) -> dict:
        """Serialize the user object to a dictionary for JSON storage."""
        return {
            "name": self.name,
            "password": self.password,
            "borrowed_books": [dict(entry) for entry in self.borrowed_books],
        }

    @classmethod
    def from_dict(cls, data: dict) -> User:
        """Create a User instance from a dictionary."""
        return cls(
            name=data["name"],
            password=data["password"],
            borrowed_books=data.get("borrowed_books", []),
        )