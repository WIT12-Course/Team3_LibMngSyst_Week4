import json
from pathlib import Path
from typing import Any

from library import Library
from models.book import Book, seed_books
from models.user import User


class Storage:
    """Load and save library data in a JSON file."""

    def __init__(self, file_path: str | Path | None = None) -> None:
        self.file_path = (
            Path(file_path)
            if file_path is not None
            else Path(__file__).resolve().parent / "data" / "library.json"
        )

    def load_library(self) -> Library:
        if not self.file_path.exists():
            library = Library("My Library")
            library.books.extend(seed_books())
            self.save_library(library)
            return library

        with self.file_path.open("r", encoding="utf-8") as file:
            data: Any = json.load(file)

        if not isinstance(data, dict):
            raise ValueError(f"Invalid library data in {self.file_path}: expected an object.")

        name = data.get("name")
        books_data = data.get("books")
        users_data = data.get("users")
        if not isinstance(name, str):
            raise ValueError(f"Invalid library data in {self.file_path}: 'name' must be a string.")
        if not isinstance(books_data, list) or not isinstance(users_data, list):
            raise ValueError(
                f"Invalid library data in {self.file_path}: 'books' and 'users' must be lists."
            )

        library = Library(name)
        for book_data in books_data:
            if not isinstance(book_data, dict):
                raise ValueError(f"Invalid book entry in {self.file_path}: expected an object.")
            library.books.append(Book.from_dict(book_data))

        for user_data in users_data:
            if not isinstance(user_data, dict):
                raise ValueError(f"Invalid user entry in {self.file_path}: expected an object.")
            library.users.append(
                User.from_dict(self._normalize_user_data(user_data, library.books))
            )

        return library

    def save_library(self, library: Library) -> None:
        data = {
            "name": library.name,
            "books": [book.to_dict() for book in library.books],
            "users": [user.to_dict() for user in library.users],
        }
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        
        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
            file.write("\n")

    @staticmethod
    def _normalize_user_data(
        user_data: dict[str, Any],
        books: list[Book],
    ) -> dict[str, Any]:
        borrowed_books = user_data.get("borrowed_books", [])
        if not isinstance(borrowed_books, list):
            return user_data

        normalized_borrowed_books = []
        for entry in borrowed_books:
            if isinstance(entry, str):
                matches = [
                    book
                    for book in books
                    if book.title.strip().casefold() == entry.strip().casefold()
                ]
                if len(matches) == 1:
                    normalized_borrowed_books.append(
                        {"title": matches[0].title, "author": matches[0].author}
                    )
                    continue
            normalized_borrowed_books.append(entry)

        return {**user_data, "borrowed_books": normalized_borrowed_books}
