import unittest

from models.book import Book
from models.user import User


class TestUser(unittest.TestCase):

    def setUp(self):
        self.user = User("Ali", "1234")
        self.book = Book("1984", "George Orwell", 1949)

    def test_legacy_book_return(self):
        user = User.from_dict({
            "name": "Ali",
            "password": "1234",
            "borrowed_books": ["1984"]
        })

        book = Book("1984", "George Orwell", 1949, True, "Ali")

        self.assertTrue(user.return_book(book))
        self.assertFalse(book.is_borrowed)
        self.assertIsNone(book.borrowed_by)
        self.assertEqual(user.borrowed_books, [])

    def test_ownership_protection(self):
        user = User("Mehmet", "1234", [
            {"title": "1984", "author": "George Orwell"}
        ])

        book = Book("1984", "George Orwell", 1949, True, "Ali")

        self.assertFalse(user.return_book(book))
        self.assertTrue(book.is_borrowed)
        self.assertEqual(book.borrowed_by, "Ali")

    def test_legacy_ownership_protection(self):
        user = User.from_dict({
            "name": "Mehmet",
            "password": "1234",
            "borrowed_books": ["1984"]
        })

        book = Book("1984", "George Orwell", 1949, True, "Ali")

        self.assertFalse(user.return_book(book))
        self.assertTrue(book.is_borrowed)
        self.assertEqual(book.borrowed_by, "Ali")

    def test_list_borrowed_books(self):
        self.assertTrue(self.user.borrow_book(self.book))

        self.assertEqual(
            self.user.list_borrowed_books(),
            [{"title": "1984", "author": "George Orwell"}]
        )

    def test_backward_compatible_alias(self):
        self.user.borrow_book(self.book)

        self.assertEqual(
            self.user.show_borrowed_books(),
            self.user.list_borrowed_books()
        )

    def test_borrowed_list_protection(self):
        self.user.borrow_book(self.book)

        returned_list = self.user.list_borrowed_books()
        returned_list.clear()

        self.assertEqual(len(self.user.borrowed_books), 1)


if __name__ == "__main__":
    unittest.main()