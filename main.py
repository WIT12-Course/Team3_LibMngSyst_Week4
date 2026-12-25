from library import Library
from models.user import User


def main():
    library = Library("My Library")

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
            user_menu(library, user)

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
                library.add_user(new_user)
                print("Registration successful!")
            except ValueError as error:
                print(error)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please select 1, 2 or 3.")


def user_menu(library, user):

    while True:
        print("\n========== USER MENU ==========")
        print("1. Show all books")
        print("2. Search book")
        print("3. Borrow book")
        print("4. Return book")
        print("5. Logout")

        choice = input("Please select an option: ").strip()

        if choice == "1":
            library.show_all_books()

        elif choice == "2":
            title = input("Enter book title: ").strip()
            book = library.search_book(title)

            if book:
                book.show_info()
            else:
                print("Book not found.")

        elif choice == "3":
            title = input("Enter book title to borrow: ").strip()
            book = library.search_book(title)

            if book is None:
                print("Book not found.")
            else:
                user.borrow_book(book)

        elif choice == "4":
            title = input("Enter book title to return: ").strip()
            book = library.search_book(title)

            if book is None:
                print("Book not found.")
            else:
                user.return_book(book)

        elif choice == "5":
            print("Logged out successfully.")
            break

        else:
            print("Invalid option. Please select 1-5.")


if __name__ == "__main__":
    main()