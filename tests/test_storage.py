import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from library import Library
from storage import Storage
from models.book import Book, Novel, Magazine
from models.user import User


class TestStorage(unittest.TestCase):

    def setUp(self):
        self.temp_dir = TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.path = Path(self.temp_dir.name) / "library.json"
        self.storage = Storage(self.path)

        self.library = Library("Test Library")

        self.book = Book("The Hobbit", "J.R.R. Tolkien", 1937)
        self.novel = Novel(
            "1984", "George Orwell", 1949, genre="Dystopian"
        )
        self.magazine = Magazine(
            "National Geographic", "Editorial Team", 2026,
            issue="December 2026"
        )

        self.user = User("Ali", "1234")

        self.library.books.extend([
            self.book, self.novel, self.magazine
        ])
        self.library.users.append(self.user)

    def save_and_load(self):
        self.storage.save_library(self.library)
        return self.storage.load_library()

    def test_save_file(self):
        self.storage.save_library(self.library)
        self.assertTrue(self.path.exists())

    def test_library_name(self):
        restored = self.save_and_load()
        self.assertEqual(restored.name, "Test Library")

    def test_book_count(self):
        restored = self.save_and_load()
        self.assertEqual(len(restored.books), 3)

    def test_user_count(self):
        restored = self.save_and_load()
        self.assertEqual(len(restored.users), 1)

    def test_book_type(self):
        restored = self.save_and_load()
        self.assertIs(type(restored.books[0]), Book)

    def test_novel_type_and_genre(self):
        restored = self.save_and_load()
        self.assertIsInstance(restored.books[1], Novel)
        self.assertEqual(restored.books[1].genre, "Dystopian")

    def test_magazine_type_and_issue(self):
        restored = self.save_and_load()
        self.assertIsInstance(restored.books[2], Magazine)
        self.assertEqual(
            restored.books[2].issue, "December 2026"
        )

    def test_user_credentials(self):
        restored = self.save_and_load()
        self.assertEqual(restored.users[0].name, "Ali")
        self.assertEqual(restored.users[0].password, "1234")

    def test_borrowed_book_persistence(self):
        self.assertTrue(self.user.borrow_book(self.book))

        restored = self.save_and_load()

        self.assertTrue(restored.books[0].is_borrowed)
        self.assertEqual(restored.books[0].borrowed_by, "Ali")
        self.assertEqual(
            restored.users[0].borrowed_books,
            [{"title": "The Hobbit", "author": "J.R.R. Tolkien"}]
        )

    def test_returned_book_persistence(self):
        self.assertTrue(self.user.borrow_book(self.book))
        self.assertTrue(self.user.return_book(self.book))

        restored = self.save_and_load()

        self.assertFalse(restored.books[0].is_borrowed)
        self.assertIsNone(restored.books[0].borrowed_by)
        self.assertEqual(restored.users[0].borrowed_books, [])

    def test_empty_library(self):
        self.storage.save_library(Library("Empty Library"))
        restored = self.storage.load_library()

        self.assertEqual(restored.books, [])
        self.assertEqual(restored.users, [])

    def test_invalid_json(self):
        self.path.write_text("{invalid json", encoding="utf-8")

        with self.assertRaises(json.JSONDecodeError):
            self.storage.load_library()

    def test_invalid_structure(self):
        self.path.write_text("[]", encoding="utf-8")

        with self.assertRaises(ValueError):
            self.storage.load_library()

    def test_missing_required_fields(self):
        self.path.write_text(
            '{"name": "Test Library"}',
            encoding="utf-8"
        )

        with self.assertRaises(ValueError):
            self.storage.load_library()

    def test_unicode(self):
        self.library.name = "İstanbul Kütüphanesi"
        restored = self.save_and_load()

        self.assertEqual(
            restored.name, "İstanbul Kütüphanesi"
        )

    def test_legacy_json_conversion(self):
        self.user.borrow_book(self.book)
        self.storage.save_library(self.library)

        data = json.loads(
            self.path.read_text(encoding="utf-8")
        )

        data["users"][0]["borrowed_books"] = ["The Hobbit"]

        self.path.write_text(
            json.dumps(data),
            encoding="utf-8"
        )

        restored = self.storage.load_library()

        self.assertEqual(
            restored.users[0].borrowed_books,
            [{"title": "The Hobbit", "author": "J.R.R. Tolkien"}]
        )

    def test_legacy_book_return(self):
        self.user.borrow_book(self.book)
        self.storage.save_library(self.library)

        data = json.loads(
            self.path.read_text(encoding="utf-8")
        )

        data["users"][0]["borrowed_books"] = ["The Hobbit"]

        self.path.write_text(
            json.dumps(data),
            encoding="utf-8"
        )

        restored = self.storage.load_library()

        self.assertTrue(
            restored.users[0].return_book(restored.books[0])
        )
        self.assertFalse(restored.books[0].is_borrowed)


if __name__ == "__main__":
    unittest.main()