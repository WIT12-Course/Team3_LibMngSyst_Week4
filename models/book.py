from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from user import User


class Book:
    def __init__(self, title: str, author: str, publication_year: int, 
                 is_borrowed: bool, borrowed_by: str | None = None):
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self.is_borrowed = is_borrowed
        self.borrowed_by = borrowed_by

    def show_info(self) -> str:
        status = f"Borrowed by {self.borrowed_by}" if self.is_borrowed else "Available"
        return f"{self.title} - {self.author} ({self.publication_year}) [{status}]"

    
    def borrow(self, user: User) -> bool:
        if self.is_borrowed:
            return False
        self.is_borrowed = True
        self.borrowed_by = user.name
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
    
class Novel(Book):
    """Subclass representing a novel with an additional genre attribute."""

    def __init__(self, title: str, author: str, publication_year: int, 
                 is_borrowed: bool, borrowed_by: str | None = None, genre: str | None = None):
        super().__init__(title, author, publication_year, is_borrowed, borrowed_by)
        self.genre = genre

    def show_info(self):
        base_info = super().show_info()
        return f"{base_info} | Genre: {self.genre}"
    
        #print(f"Genre: {self.genre}")

    def to_dict(self):
        data = super().to_dict()
        data["genre"] = self.genre
        return data
    
class Magazine(Book):
    def __init__(self, title: str, author: str, publication_year: int, 
                 is_borrowed: bool, borrowed_by: str | None = None, 
                 issue: str | None = None):
        super().__init__(title, author, publication_year, is_borrowed, borrowed_by)
        self.issue = issue

    def show_info(self) -> str:
        base_info = super().show_info()
        return f"{base_info} | Issue: {self.issue}"

    def to_dict(self):
        data = super().to_dict()
        data["issue"] = self.issue
        return data
