import unittest

from pathlib import Path
from tempfile import TemporaryDirectory

from models.book import Book, Novel, Magazine, seed_books
from library import Library
from storage import Storage


class TestSeedBooks(unittest.TestCase):

    def setUp(self):
        self.books = seed_books()

    def test_total_book_count(self):
        self.assertEqual(len(self.books), 12)

    def test_book_count(self):
        self.assertEqual(
            sum(type(book) is Book for book in self.books),
            4
        )

    def test_novel_count(self):
        self.assertEqual(
            sum(isinstance(book, Novel) for book in self.books),
            4
        )

    def test_magazine_count(self):
        self.assertEqual(
            sum(isinstance(book, Magazine) for book in self.books),
            4
        )

    def test_all_books_available(self):
        self.assertTrue(
            all(not book.is_borrowed for book in self.books)
        )

    def test_borrower_fields_empty(self):
        self.assertTrue(
            all(book.borrowed_by is None for book in self.books)
        )

    def test_no_duplicate_books(self):
        book_keys = {
            (book.title, book.author)
            for book in self.books
        }

        self.assertEqual(len(book_keys), len(self.books))

    def test_novel_genres(self):
        novels = [
            book for book in self.books
            if isinstance(book, Novel)
        ]

        self.assertEqual(len(novels), 4)
        self.assertTrue(all(book.genre for book in novels))

    def test_magazine_issues(self):
        magazines = [
            book for book in self.books
            if isinstance(book, Magazine)
        ]

        self.assertEqual(len(magazines), 4)
        self.assertTrue(all(book.issue for book in magazines))

    def test_json_save_load_compatibility(self):
        with TemporaryDirectory() as temp_dir:
            library = Library("Seed Test Library")
            library.books.extend(self.books)

            storage = Storage(
                Path(temp_dir) / "library.json"
            )

            storage.save_library(library)
            restored = storage.load_library()

            self.assertEqual(len(restored.books), 12)

            for original, loaded in zip(
                self.books, restored.books
            ):
                self.assertIs(type(original), type(loaded))
                self.assertEqual(
                    original.to_dict(),
                    loaded.to_dict()
                )

    def test_independent_book_objects(self):
        new_books = seed_books()

        self.assertEqual(len(new_books), len(self.books))

        for original, new in zip(self.books, new_books):
            self.assertIsNot(original, new)


if __name__ == "__main__":
    unittest.main()