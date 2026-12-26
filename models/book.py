from __future__ import annotations
from typing import TYPE_CHECKING, Any
if TYPE_CHECKING:
    from user import User


class Book:
    """Base class representing a book in the library."""
    def __init__(
        self,
        title: str,
        author: str,
        publication_year: int,
        is_borrowed: bool = False,
        borrowed_by: str | None = None,
    ) -> None:
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self.is_borrowed = bool(is_borrowed)
        self.borrowed_by = borrowed_by if self.is_borrowed else None

    def show_info(self) -> str:
        status = f"Borrowed by {self.borrowed_by}" if self.is_borrowed else "Available"
        return f"{self.title} - {self.author} ({self.publication_year}) [{status}]"

    
    def borrow(self, user: User) -> bool:
        if self.is_borrowed:
            return False
        borrower_name = user.name if hasattr(user, "name") else str(user).strip()
        if not borrower_name:
            return False
        self.is_borrowed = True
        self.borrowed_by = borrower_name
        return True

    def return_book(self) -> bool:
        if not self.is_borrowed:
            return False
        self.is_borrowed = False
        self.borrowed_by = None
        return True
        
    def to_dict(self):
        """Serialize the book object to a dictionary for JSON storage."""
        return {
            "title": self.title,
            "author": self.author,
            "publication_year": self.publication_year,
            "is_borrowed": self.is_borrowed,
            "borrowed_by": self.borrowed_by
        }
    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Book:
        """Deserialize a Book, Novel, or Magazine instance from a dictionary."""
        book_type = data.get("type")
        if not book_type:
            if "genre" in data:
                book_type = "Novel"
            elif "issue" in data:
                book_type = "Magazine"
            else:
                book_type = "Book"

        is_borrowed = bool(data.get("is_borrowed", data.get("isborrowed", False)))
        borrowed_by = data.get("borrowed_by") if is_borrowed else None

        common = {
            "title": data["title"],
            "author": data["author"],
            "publication_year": int(data["publication_year"]),
            "is_borrowed": is_borrowed,
            "borrowed_by": borrowed_by,
        }

        if book_type == "Novel":
            return Novel(genre=data.get("genre"), **common)
        if book_type == "Magazine":
            return Magazine(issue=data.get("issue"), **common)
        return cls(**common)
    
class Novel(Book):
    """Subclass representing a novel with an additional genre attribute."""

    def __init__(
        self,
        title: str,
        author: str,
        publication_year: int,
        is_borrowed: bool = False,
        borrowed_by: str | None = None,
        genre: str | None = None,
    ) -> None:
        super().__init__(title, author, publication_year, is_borrowed, borrowed_by)
        self.genre = genre

    def show_info(self) -> str:
        base_info = super().show_info()
        return f"{base_info} | Genre: {self.genre}"

    def to_dict(self) -> dict[str, Any]:
        data = super().to_dict()
        data["genre"] = self.genre
        return data
    
class Magazine(Book):
    def __init__(
        self,
        title: str,
        author: str,
        publication_year: int,
        is_borrowed: bool = False,
        borrowed_by: str | None = None,
        issue: str | int | None = None,
    ) -> None:
        super().__init__(title, author, publication_year, is_borrowed, borrowed_by)
        self.issue = issue

    def show_info(self) -> str:
        base_info = super().show_info()
        return f"{base_info} | Issue: {self.issue}"

    def to_dict(self) -> dict[str, Any]:
        data = super().to_dict()
        data["issue"] = self.issue
        return data


def seed_books() -> list[Book]:
    """Create the initial set of books for a new library."""
    return [
        Book("The Hobbit", "J.R.R. Tolkien", 1937),
        Book("Pride and Prejudice", "Jane Austen", 1813),
        Book("The Great Gatsby", "F. Scott Fitzgerald", 1925),
        Book("Frankenstein", "Mary Shelley", 1818),
        Novel("1984", "George Orwell", 1949, genre="Dystopian"),
        Novel("Dune", "Frank Herbert", 1965, genre="Science Fiction"),
        Novel("Jane Eyre", "Charlotte Bronte", 1847, genre="Gothic"),
        Novel("The Moonstone", "Wilkie Collins", 1868, genre="Mystery"),
        Magazine("Science Weekly", "Science Weekly Editors", 2026, issue="January 2026"),
        Magazine("History Today", "History Today Editors", 2026, issue="February 2026"),
        Magazine("Nature Review", "Nature Review Editors", 2026, issue="March 2026"),
        Magazine("Travel World", "Travel World Editors", 2026, issue="April 2026"),
    ]
