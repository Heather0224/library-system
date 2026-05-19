class Book:
    def __init__(self, isbn, title, author):
        if not isinstance(isbn, str) or isbn.strip() == "":
            raise ValueError("ISBN must be a non-empty string!")
        if not isinstance(title, str) or title.strip() == "":
            raise ValueError("Title must be a non-empty string!")
        if not isinstance(author, str) or author.strip() == "":
            raise ValueError("Author must be a non-empty string!")
        
        self._isbn = isbn
        self._title = title
        self._author = author
        self._is_available = True
        
    def get_isbn(self):
        return self._isbn

    def get_title(self):
        return self._title

    def get_author(self):
        return self._author

    def is_available(self):
        return self._is_available

    def check_out(self):
        if self._is_available:
            self._is_available = False
        else:
            raise ValueError("Book is already borrowed!")
        
    def return_book(self):
        if not self._is_available:
            self._is_available = True
        else:
            raise ValueError("Book is already available!")

class Member:
    max_borrow = 3
    def __init__(self, member_id, name):
        if not isinstance(member_id, str) or member_id.strip() == "":
            raise ValueError("Member ID must be a non-empty string!")
        if not isinstance(name, str) or name.strip() == "":
            raise ValueError("Member name must be a non-empty string!")
        
        self._member_id = member_id
        self._name = name
        self._borrowed_books = []

    def get_member_id(self):
        return self._member_id

    def get_name(self):
        return self._name

    def get_borrowed_books(self):
        return self._borrowed_books.copy()

    def borrow_book(self, book):
        if not isinstance(book, Book):
            raise ValueError("Only Book objects can be borrowed!")
        if len(self._borrowed_books) >= self.max_borrow:
            raise ValueError(f"Cannot borrow more than {self.max_borrow} books!")
        if book in self._borrowed_books:
            raise ValueError("This book is already borrowed!")
        self._borrowed_books.append(book)

    def return_book(self, book):
        if not isinstance(book, Book):
            raise ValueError("Only Book objects can be returned!")
        if book not in self._borrowed_books:
            raise ValueError("This book was not borrowed!")
        self._borrowed_books.remove(book)

class Library:
    def __init__(self):
        self._books = []
        self._members = []

    def _find_book_by_isbn(self, isbn):
        for book in self._books:
            if book.get_isbn() == isbn:
                return book
        return None

    def _find_member_by_id(self, member_id):
        for member in self._members:
            if member.get_member_id() == member_id:
                return member
        return None

    def add_book(self, book):
        if not isinstance(book, Book):
            print("Add book failed: Only Book objects are allowed!")
            return
        if self._find_book_by_isbn(book.get_isbn()) is not None:
            print("This book already exists in the library.")
            return
        self._books.append(book)
        print(f"Book '{book.get_title()}' (ISBN: {book.get_isbn()}) added successfully!")

    def add_member(self, member):
        if not isinstance(member, Member):
            print("Add member failed: Only Member objects are allowed!")
            return
        if self._find_member_by_id(member.get_member_id()) is not None:
            print("You have been a member of this library!")
            return
        self._members.append(member)
        print(f"Member '{member.get_name()}' (ID: {member.get_member_id()}) registered successfully!")

    def check_out_book(self, isbn, member_id):
        book = self._find_book_by_isbn(isbn)
        member = self._find_member_by_id(member_id)
        if book is None:
            print("This book does not exist!")
            return
        if member is None:
            print("This member does not exist!")
            return
        try:
            member.borrow_book(book)
            book.check_out()
            print(f"Member {member_id} borrowed book {isbn} ('{book.get_title()}').")
        except ValueError as e:
            print(f"Checkout failed: {e}")

    def return_book(self, isbn, member_id):
        book = self._find_book_by_isbn(isbn)
        member = self._find_member_by_id(member_id)
        if book is None:
            print("This book does not exist!")
            return
        if member is None:
            print("This member does not exist!")
            return
        try:
            member.return_book(book)
            book.return_book()
            print(f"Member {member_id} returned book {isbn} ('{book.get_title()}').")
        except ValueError as e:
            print(f"Return failed: {e}")

    def get_available_books(self):
        return [book for book in self._books if book.is_available()]

    def get_member_books(self, member_id):
        member = self._find_member_by_id(member_id)
        if member is None:
            print("This member does not exist!")
            return []
        return member.get_borrowed_books()





