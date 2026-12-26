import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from library import Library
from storage import Storage


class TestStartup(unittest.TestCase):

    def setUp(self):
        temp_dir = TemporaryDirectory()
        self.addCleanup(temp_dir.cleanup)

        self.root = Path(temp_dir.name)
        self.file_path = self.root / "library.json"
        self.storage = Storage(self.file_path)

    def test_missing_json_created(self):
        self.storage.load_library()
        self.assertTrue(self.file_path.is_file())

    def test_initial_book_count(self):
        library = self.storage.load_library()
        self.assertEqual(len(library.books), 12)

    def test_initial_user_list_empty(self):
        library = self.storage.load_library()
        self.assertEqual(len(library.users), 0)

    def test_initial_books_available(self):
        library = self.storage.load_library()
        self.assertTrue(
            all(not book.is_borrowed for book in library.books)
        )

    def test_no_duplicates_after_reload(self):
        self.storage.load_library()
        restored = self.storage.load_library()
        self.assertEqual(len(restored.books), 12)

    def test_existing_json_preserved(self):
        library = self.storage.load_library()
        original_data = self.file_path.read_bytes()

        restored = self.storage.load_library()

        self.assertEqual(
            [book.to_dict() for book in restored.books],
            [book.to_dict() for book in library.books]
        )
        self.assertEqual(
            self.file_path.read_bytes(), original_data
        )

    def test_missing_directory_created(self):
        path = self.root / "new_data" / "library.json"
        Storage(path).save_library(Library("Test Library"))
        self.assertTrue(path.parent.is_dir())

    def test_json_saved_in_new_directory(self):
        path = self.root / "new_data" / "library.json"
        Storage(path).save_library(Library("Test Library"))
        self.assertTrue(path.is_file())

    def test_saved_json_loaded(self):
        path = self.root / "new_data" / "library.json"
        storage = Storage(path)

        storage.save_library(Library("Test Library"))

        self.assertEqual(
            storage.load_library().name,
            "Test Library"
        )

    def test_complete_first_startup(self):
        path = self.root / "first_start" / "library.json"
        library = Storage(path).load_library()

        self.assertTrue(path.is_file())
        self.assertEqual(len(library.books), 12)


if __name__ == "__main__":
    unittest.main()