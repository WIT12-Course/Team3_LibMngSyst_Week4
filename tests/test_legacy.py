import json
import unittest

from pathlib import Path
from tempfile import TemporaryDirectory
from storage import Storage


class TestLegacyIntegration(unittest.TestCase):

    def setUp(self):
        self.temp_dir = TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.path = Path(self.temp_dir.name) / "library.json"

        data = {
            "name": "Legacy Test Library",
            "books": [
                {
                    "title": "Python",
                    "author": "Author A",
                    "publication_year": 2020,
                    "is_borrowed": True,
                    "borrowed_by": "Ali"
                },
                {
                    "title": "Python",
                    "author": "Author B",
                    "publication_year": 2021,
                    "is_borrowed": True,
                    "borrowed_by": "Mehmet"
                }
            ],
            "users": [
                {
                    "name": "Ali",
                    "password": "1234",
                    "borrowed_books": ["Python"]
                },
                {
                    "name": "Mehmet",
                    "password": "5678",
                    "borrowed_books": ["Python"]
                }
            ]
        }

        self.path.write_text(
            json.dumps(data),
            encoding="utf-8"
        )

        self.storage = Storage(self.path)
        self.library = self.storage.load_library()

        ali = self.library.search_user("Ali")
        mehmet = self.library.search_user("Mehmet")
        if ali is None or mehmet is None:
            raise AssertionError("Expected both legacy test users to be loaded.")

        self.ali = ali
        self.mehmet = mehmet

        self.book_a = self.library.books[0]
        self.book_b = self.library.books[1]

    def return_and_reload(self):
        self.assertTrue(self.ali.return_book(self.book_a))
        self.assertTrue(self.mehmet.return_book(self.book_b))

        self.storage.save_library(self.library)

        return self.storage.load_library()

    def test_both_books_loaded(self):
        self.assertEqual(len(self.library.books), 2)

    def test_both_users_loaded(self):
        self.assertEqual(len(self.library.users), 2)

    def test_ali_cannot_return_mehmets_book(self):
        self.assertFalse(self.ali.return_book(self.book_b))
        self.assertTrue(self.book_b.is_borrowed)
        self.assertEqual(self.book_b.borrowed_by, "Mehmet")

    def test_mehmet_cannot_return_alis_book(self):
        self.assertFalse(self.mehmet.return_book(self.book_a))
        self.assertTrue(self.book_a.is_borrowed)
        self.assertEqual(self.book_a.borrowed_by, "Ali")

    def test_ali_returns_own_book(self):
        self.assertTrue(self.ali.return_book(self.book_a))
        self.assertFalse(self.book_a.is_borrowed)
        self.assertEqual(self.ali.borrowed_books, [])

    def test_mehmet_returns_own_book(self):
        self.assertTrue(self.mehmet.return_book(self.book_b))
        self.assertFalse(self.book_b.is_borrowed)
        self.assertEqual(self.mehmet.borrowed_books, [])

    def test_books_available_after_reload(self):
        restored = self.return_and_reload()

        self.assertTrue(
            all(not book.is_borrowed for book in restored.books)
        )

    def test_borrower_information_cleared(self):
        restored = self.return_and_reload()

        self.assertTrue(
            all(book.borrowed_by is None for book in restored.books)
        )

    def test_borrowed_lists_empty_after_reload(self):
        restored = self.return_and_reload()

        self.assertTrue(
            all(not user.borrowed_books for user in restored.users)
        )


if __name__ == "__main__":
    unittest.main()