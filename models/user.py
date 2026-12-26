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

    @staticmethod
    def _entry_key(entry: dict[str, str]) -> tuple[str, str]:
        return (
            str(entry.get("title", "")).strip().lower(),
            str(entry.get("author", "")).strip().lower(),
        )

    @staticmethod
    def _extract_owner_name(book: Book) -> str | None:
        if not hasattr(book, "borrowed_by"):
            return None
        owner = getattr(book, "borrowed_by", None)
        if owner is None:
            return None
        if isinstance(owner, str):
            cleaned = owner.strip()
            return cleaned or None
        owner_name = getattr(owner, "name", None)
        if isinstance(owner_name, str) and owner_name.strip():
            return owner_name.strip()
        return None

    def _is_borrowed_by_self(self, book: Book) -> bool:
        if not hasattr(book, "borrowed_by"):
            return True
        owner_name = self._extract_owner_name(book)
        if owner_name is None:
            return False
        return owner_name.lower() == self.name.lower()

    def _find_borrowed_index(self, title: str, author: str) -> int | None:
        target_title = title.lower()
        target_author = author.lower()

        if target_author:
            exact_index = next(
                (
                    i
                    for i, entry in enumerate(self.borrowed_books)
                    if self._entry_key(entry) == (target_title, target_author)
                ),
                None,
            )
            if exact_index is not None:
                return exact_index

        legacy_matches = [
            i
            for i, entry in enumerate(self.borrowed_books)
            if str(entry.get("title", "")).strip().lower() == target_title
            and not str(entry.get("author", "")).strip()
        ]
        if len(legacy_matches) == 1:
            return legacy_matches[0]

        return None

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
        """Return a borrowed book after verifying ownership and remove it from the list."""
        title = str(getattr(book, "title", book)).strip()
        author = str(getattr(book, "author", "")).strip()
        label = f"{title} ({author})" if author else title

        match_index = self._find_borrowed_index(title, author)
        if match_index is None or not self._is_borrowed_by_self(book):
            print(f"{self.name} has not borrowed {label}.")
            return False

        if not book.return_book():
            return False

        entry = self.borrowed_books.pop(match_index)
        if author and not str(entry.get("author", "")).strip():
            entry["author"] = author
        return True

    def list_borrowed_books(self) -> list[dict[str, str]]:
        """Return a copy of the books currently borrowed by the user."""
        return [dict(entry) for entry in self.borrowed_books]

    def show_borrowed_books(self) -> list[dict[str, str]]:
        """Backward-compatible alias for list_borrowed_books()."""
        return self.list_borrowed_books()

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
            name=data.get("name", ""),
            password=data.get("password", ""),
            borrowed_books=data.get("borrowed_books") or [],
        )
