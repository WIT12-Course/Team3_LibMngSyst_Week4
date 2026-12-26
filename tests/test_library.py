import unittest #Python test modülünü yükler.

from io import StringIO
from contextlib import redirect_stdout

from models.book import Book, Novel, Magazine
from models.user import User
from library import Library

class TestLibrary(unittest.TestCase): #Test sınıfını oluşturur.

    def setUp(self): #Her testten önce yeni test nesneleri oluşturur.
        self.library = Library("Test Library")
        self.book = Book("1984", "George Orwell", 1949, False)
        self.user = User("Ali", "1234")

    def test_library_initialization(self): #LIB-001 test senaryosunu gerçekleştirir.
        self.assertEqual(self.library.name, "Test Library")
        self.assertEqual(self.library.books, [])
        self.assertEqual(self.library.users, [])
        #assertEqual() Beklenen ve gerçek değerleri karşılaştırır.

    def test_add_book(self):
        self.library.add_book(self.book)

        self.assertEqual(len(self.library.books), 1)
        self.assertIn(self.book, self.library.books)

    def test_duplicate_book(self):
        self.library.add_book(self.book)

        duplicate_book = Book("1984", "George Orwell", 1949, False)
        self.library.add_book(duplicate_book)

        self.assertEqual(len(self.library.books), 1)

    def test_add_user(self):
        self.library.add_user(self.user)

        self.assertEqual(len(self.library.users), 1)
        self.assertIn(self.user, self.library.users)

    def test_duplicate_user(self):
        self.library.add_user(self.user)

        duplicate_user = User("Ali", "5678")
        self.library.add_user(duplicate_user)

        self.assertEqual(len(self.library.users), 1)

    def test_valid_login(self):
        self.library.add_user(self.user)

        result = self.library.login("Ali", "1234")

        self.assertIs(result, self.user)

    def test_invalid_password(self):
        self.library.add_user(self.user)

        result = self.library.login("Ali", "9999")

        self.assertIsNone(result)

    def test_search_existing_book(self):
        self.library.add_book(self.book)

        result = self.library.search_book("1984")

        self.assertIs(result, self.book)

    def test_search_missing_book(self):
        result = self.library.search_book("Unknown Book")

        self.assertIsNone(result)

    def test_search_existing_user(self):
        self.library.add_user(self.user)

        result = self.library.search_user("Ali")

        self.assertIs(result, self.user)

    def test_search_missing_user(self):
        result = self.library.search_user("Unknown User")

        self.assertIsNone(result)

    def test_show_all_books(self):
        self.library.add_book(self.book)

        output = StringIO()

        with redirect_stdout(output):
            self.library.show_all_books()

        self.assertIn(self.book.show_info(), output.getvalue())

    def test_same_title_different_author(self):
        self.library.add_book(self.book)

        another_book = Book("1984", "Another Author", 2022, False)
        self.library.add_book(another_book)

        self.assertEqual(len(self.library.books), 2)
        self.assertIn(self.book, self.library.books)
        self.assertIn(another_book, self.library.books)

    def test_borrow_book(self):
        result = self.user.borrow_book(self.book)

        self.assertTrue(result)
        self.assertTrue(self.book.is_borrowed)
        self.assertEqual(self.book.borrowed_by, "Ali")
        self.assertIn(
            {"title": "1984", "author": "George Orwell"},
            self.user.borrowed_books)

    def test_double_borrowing(self):
        another_user = User("Mehmet", "5678")

        self.assertTrue(self.user.borrow_book(self.book))
        result = another_user.borrow_book(self.book)

        self.assertFalse(result)
        self.assertTrue(self.book.is_borrowed)
        self.assertEqual(self.book.borrowed_by, "Ali")
        self.assertEqual(
            self.user.borrowed_books,
            [{"title": "1984", "author": "George Orwell"}])
        self.assertEqual(another_user.borrowed_books, [])

    def test_return_book(self):
        self.assertTrue(self.user.borrow_book(self.book))
        result = self.user.return_book(self.book)

        self.assertTrue(result)
        self.assertFalse(self.book.is_borrowed)
        self.assertIsNone(self.book.borrowed_by)
        self.assertEqual(self.user.borrowed_books, [])
        self.assertIn("[Available]", self.book.show_info())

    def test_unauthorized_return(self):
        another_user = User("Mehmet", "5678")

        self.assertTrue(self.user.borrow_book(self.book))
        result = another_user.return_book(self.book)

        self.assertFalse(result)
        self.assertTrue(self.book.is_borrowed)
        self.assertEqual(self.book.borrowed_by, "Ali")
        self.assertEqual(
            self.user.borrowed_books,
            [{"title": "1984", "author": "George Orwell"}])
        self.assertEqual(another_user.borrowed_books, [])

    def test_novel_information(self):
        novel = Novel(
            "1984", "George Orwell", 1949,
            False, None, "Dystopian"
        )

        self.assertEqual(novel.genre, "Dystopian")
        self.assertEqual(
            novel.show_info(),
            "1984 - George Orwell (1949) [Available] | Genre: Dystopian"
        )

    def test_magazine_information(self):
        magazine = Magazine(
            "National Geographic", "Editorial Team", 2026,
            False, None, "December 2026"
        )

        self.assertEqual(magazine.issue, "December 2026")
        self.assertEqual(
            magazine.show_info(),
            "National Geographic - Editorial Team (2026) [Available] | Issue: December 2026"
        )

    def test_borrow_same_title_different_author(self):
        another_book = Book("1984", "Another Author", 2022, False)

        self.library.add_book(self.book)
        self.library.add_book(another_book)

        self.assertEqual(len(self.library.books), 2)
        self.assertTrue(self.user.borrow_book(self.book))
        self.assertTrue(self.user.borrow_book(another_book))

        self.assertTrue(self.book.is_borrowed)
        self.assertTrue(another_book.is_borrowed)
        self.assertEqual(len(self.user.borrowed_books), 2)

    def test_book_serialization(self):
        expected = {
            "title": "1984",
            "author": "George Orwell",
            "publication_year": 1949,
            "is_borrowed": False,
            "borrowed_by": None
        }

        self.assertEqual(self.book.to_dict(), expected)

    def test_novel_serialization(self):
        novel = Novel(
            "1984", "George Orwell", 1949,
            False, None, "Dystopian"
        )

        expected = {
            "title": "1984",
            "author": "George Orwell",
            "publication_year": 1949,
            "is_borrowed": False,
            "borrowed_by": None,
            "genre": "Dystopian"
        }

        self.assertEqual(novel.to_dict(), expected)

    def test_magazine_serialization(self):
        magazine = Magazine(
            "National Geographic", "Editorial Team",
            2026, False, None, "December 2026"
        )

        expected = {
            "title": "National Geographic",
            "author": "Editorial Team",
            "publication_year": 2026,
            "is_borrowed": False,
            "borrowed_by": None,
            "issue": "December 2026"
        }

        self.assertEqual(magazine.to_dict(), expected)

    def test_user_serialization(self):
        expected = {
            "name": "Ali",
            "password": "1234",
            "borrowed_books": []
        }

        self.assertEqual(self.user.to_dict(), expected)

    def test_user_deserialization(self):
        data = {
            "name": "Ali",
            "password": "1234",
            "borrowed_books": [
                {"title": "1984", "author": "George Orwell"}]
        }

        user = User.from_dict(data)

        self.assertIsInstance(user, User)
        self.assertEqual(user.name, "Ali")
        self.assertEqual(user.password, "1234")
        self.assertEqual(
            user.borrowed_books,
            [{"title": "1984", "author": "George Orwell"}])

    def test_borrowed_book_serialization(self):
        self.assertTrue(self.user.borrow_book(self.book))

        book_data = self.book.to_dict()
        user_data = self.user.to_dict()

        self.assertTrue(book_data["is_borrowed"])
        self.assertEqual(book_data["borrowed_by"], "Ali")
        self.assertEqual(
            user_data["borrowed_books"],
            [{"title": "1984", "author": "George Orwell"}])

if __name__ == "__main__":
    unittest.main() #Dosya doğrudan çalıştırıldığında testleri başlatır.
