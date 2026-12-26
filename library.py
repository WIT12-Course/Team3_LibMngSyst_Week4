class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
        self.users = []

    def add_book(self, book):
        
        found = False

        for existing_book in self.books:
            if existing_book.title == book.title and existing_book.author == book.author:
                found = True
                break

        if found:
            print("Bu kitap zaten mevcut.")
        else:
            self.books.append(book)
            print("Kitap basariyla eklendi.")


    def add_user(self, user):
        found = False

        for existing_user in self.users:
            if existing_user.name == user.name:
                found = True
                break

        if found:
            print("Bu kullanici zaten kayitli.")
        else:
            self.users.append(user)
            print("Kullanici basariyla eklendi.")



    def show_all_books(self):
        for book in self.books:
            print(book.show_info())

    def login(self, name, password):
        for user in self.users:
            if user.name == name and user.check_password(password):
                return user

        return None

    def search_book(self, title):
        title = title.strip().lower()

        for book in self.books:
            if book.title.strip().lower() == title:
                return book

        return None

    def search_user(self, name):
        name = name.strip().lower()

        for user in self.users:
            if user.name.strip().lower() == name:
                return user

        return None