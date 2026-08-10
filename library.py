class Book:
    def __init__(self, book_id, title, author, category, year):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.year = year
        self.borrowed = False

    def display(self):
        status = "Borrowed" if self.borrowed else "Available"

        print("-" * 60)
        print(f"Book ID           : {self.book_id}")
        print(f"Title             : {self.title}")
        print(f"Author            : {self.author}")
        print(f"Category          : {self.category}")
        print(f"Publication Year  : {self.year}")
        print(f"Status            : {status}")
        print("-" * 60)


class Library:
    def __init__(self):
        self.books = {}

    def add_book(self):
        print("\nADD NEW BOOK")

        book_id = input("Book ID: ")

        if book_id in self.books:
            print("Book ID already exists.")
            return

        title = input("Title: ")
        author = input("Author: ")
        category = input("Category: ")
        year = input("Publication Year: ")

        self.books[book_id] = Book(
            book_id,
            title,
            author,
            category,
            year
        )

        print("Book added successfully.")

    def view_books(self):
        if not self.books:
            print("No books found.")
            return

        print("\nALL BOOKS")

        for book in self.books.values():
            book.display()

    def search_book(self):
        if not self.books:
            print("No books available.")
            return

        book_id = input("Enter Book ID: ")

        book = self.books.get(book_id)

        if book:
            book.display()
        else:
            print("Book not found.")

    def update_book(self):
        if not self.books:
            print("No books available.")
            return

        book_id = input("Enter Book ID: ")

        book = self.books.get(book_id)

        if not book:
            print("Book not found.")
            return

        print("\nLeave blank to keep the current value.")

        title = input(f"Title ({book.title}): ")
        author = input(f"Author ({book.author}): ")
        category = input(f"Category ({book.category}): ")
        year = input(f"Publication Year ({book.year}): ")

        if title:
            book.title = title

        if author:
            book.author = author

        if category:
            book.category = category

        if year:
            book.year = year

        print("Book updated successfully.")

    def delete_book(self):
        if not self.books:
            print("No books available.")
            return

        book_id = input("Enter Book ID: ")

        if book_id in self.books:
            del self.books[book_id]
            print("Book deleted successfully.")
        else:
            print("Book not found.")

    def borrow_book(self):
        if not self.books:
            print("Library is empty.")
            return

        book_id = input("Enter Book ID: ")

        book = self.books.get(book_id)

        if not book:
            print("Book not found.")
            return

        if book.borrowed:
            print("Book is already borrowed.")
        else:
            book.borrowed = True
            print("Book borrowed successfully.")

    def return_book(self):
        if not self.books:
            print("Library is empty.")
            return

        book_id = input("Enter Book ID: ")

        book = self.books.get(book_id)

        if not book:
            print("Book not found.")
            return

        if not book.borrowed:
            print("This book was not borrowed.")
        else:
            book.borrowed = False
            print("Book returned successfully.")

    def available_books(self):
        found = False

        print("\nAVAILABLE BOOKS")

        for book in self.books.values():
            if not book.borrowed:
                book.display()
                found = True

        if not found:
            print("No available books.")

    def borrowed_books(self):
        found = False

        print("\nBORROWED BOOKS")

        for book in self.books.values():
            if book.borrowed:
                book.display()
                found = True

        if not found:
            print("No borrowed books.")


def display_menu():
    print("\n" + "=" * 60)
    print("           LIBRARY MANAGEMENT SYSTEM")
    print("=" * 60)
    print("1. Add Book")
    print("2. View All Books")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Borrow Book")
    print("7. Return Book")
    print("8. View Available Books")
    print("9. View Borrowed Books")
    print("10. Exit")
    print("=" * 60)


def main():
    library = Library()

    while True:
        display_menu()

        choice = input("Enter your choice (1-10): ")

        if choice == "1":
            library.add_book()

        elif choice == "2":
            library.view_books()

        elif choice == "3":
            library.search_book()

        elif choice == "4":
            library.update_book()

        elif choice == "5":
            library.delete_book()

        elif choice == "6":
            library.borrow_book()

        elif choice == "7":
            library.return_book()

        elif choice == "8":
            library.available_books()

        elif choice == "9":
            library.borrowed_books()

        elif choice == "10":
            print("\nThank you for using the Library Management System.")
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 10.")


if __name__ == "__main__":
    main()
