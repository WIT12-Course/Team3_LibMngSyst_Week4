from library import Library
from models.book import seed_books
from models.user import User
from storage import Storage


def main():
    storage = Storage()
    if storage.file_path.exists():
        library = storage.load_library()
    else:
        library = Library("My Library")
        library.books.extend(seed_books())
        storage.save_library(library)

    try:
        while True:
            print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
            print("1. Login")
            print("2. Register")
            print("3. Exit")

            choice = input("Please select an option: ").strip()

            if choice == "1":
                name = input("Enter username: ").strip()
                password = input("Enter password: ")

                user = library.login(name, password)

                if user is None:
                    print("Invalid username or password.")
                    continue

                print(f"Welcome, {user.name}!")
                if user_menu(library, user, storage):
                    break

            elif choice == "2":
                name = input("Create username: ").strip()
                password = input("Create password: ")

                if not name or not password:
                    print("Username and password cannot be empty.")
                    continue

                if library.search_user(name):
                    print("This username is already registered.")
                    continue

                try:
                    new_user = User(name, password)
                except ValueError as error:
                    print(error)
                    continue

                library.add_user(new_user)
                storage.save_library(library)
                print("Registration successful!")

            elif choice == "3":
                break

            else:
                print("Invalid option. Please select 1, 2 or 3.")
    finally:
        storage.save_library(library)
    print("Goodbye!")


def user_menu(library, user, storage) -> bool:
    while True:
        print("\n========== USER MENU ==========")
        print("1 - List all books")
        print("2 - Borrow a book")
        print("3 - Return a book")
        print("4 - Show my borrowed books")
        print("5 - Save and exit")

        choice = input("Please select an option: ").strip()

        if choice == "1":
            library.show_all_books()

        elif choice == "2":
            title = input("Enter book title to borrow: ").strip()
            book = library.search_book(title)

            if book is None:
                print("Book not found.")
            elif user.borrow_book(book):
                storage.save_library(library)

        elif choice == "3":
            title = input("Enter book title to return: ").strip()
            book = library.search_book(title)

            if book is None:
                print("Book not found.")
            elif user.return_book(book):
                storage.save_library(library)

        elif choice == "4":
            user.print_borrowed_books()

        elif choice == "5":
            print("Saving library data and exiting...")
            return True

        else:
            print("Invalid option. Please select 1-5.")


if __name__ == "__main__":
    main()