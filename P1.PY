from datetime import datetime, timedelta

# ------------------ Book Class ------------------
class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.__isbn = isbn  # private variable
        self.available = True

    def get_isbn(self):  # Encapsulation
        return self.__isbn

    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.__isbn})"

# ------------------ Member Class ------------------
class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

    def borrow_book(self, book, library):
        if book.available:
            book.available = False
            self.borrowed_books.append(book)
            library.transactions.append(Transaction(book, self))
            print(f"{self.name} borrowed {book.title}")
        else:
            print(f"{book.title} is not available")

    def return_book(self, book, library):
        if book in self.borrowed_books:
            book.available = True
            self.borrowed_books.remove(book)
            for t in library.transactions:
                if t.book == book and t.member == self and t.return_date is None:
                    t.return_date = datetime.now()
            print(f"{self.name} returned {book.title}")
        else:
            print("This book was not borrowed by you.")

    def __len__(self):  # Number of borrowed books
        return len(self.borrowed_books)

    def __str__(self):
        return f"Member: {self.name}, ID: {self.member_id}"

# ------------------ Librarian (Inheritance) ------------------
class Librarian(Member):
    def add_book(self, library, book):
        library.books.append(book)
        print(f"{book.title} added to library")

    def remove_book(self, library, book):
        if book in library.books:
            library.books.remove(book)
            print(f"{book.title} removed from library")

    def search_book(self, library, title):
        results = [book for book in library.books if title.lower() in book.title.lower()]
        return results if results else "No books found"

# ------------------ Transaction ------------------
class Transaction:
    def __init__(self, book, member):
        self.book = book
        self.member = member
        self.borrow_date = datetime.now()
        self.due_date = self.borrow_date + timedelta(days=14)  # 2 weeks
        self.return_date = None

    def __str__(self):
        status = "Returned" if self.return_date else "Not Returned"
        return f"{self.book.title} borrowed by {self.member.name}, Due: {self.due_date.date()}, Status: {status}"

# ------------------ Library ------------------
class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
        self.members = []
        self.transactions = []

    def __str__(self):
        return f"{self.name} Library with {len(self.books)} books and {len(self.members)} members"
    if __name__ == "__main__":
    library = Library("City")

    # Create librarian & members
    librarian = Librarian("Alice", 101)
    member1 = Member("Bob", 201)

    library.members.append(librarian)
    library.members.append(member1)

    # Librarian adds books
    book1 = Book("Python Basics", "John Doe", "12345")
    book2 = Book("Data Science", "Jane Smith", "67890")
    librarian.add_book(library, book1)
    librarian.add_book(library, book2)

    # Member borrows and returns a book
    member1.borrow_book(book1, library)
    member1.return_book(book1, library)

    # Search for a book
    print(librarian.search_book(library, "Python"))

    # Show transactions
    for t in library.transactions:
        print(t)


