# menu.py
from library import Library

class Menu:
    def __init__(self):
        self.library = Library()

    def display_menu(self):
        while True:
            print("\n--- Library System Menu ---")
            print("1. Add Book")
            print("2. View Books")
            print("3. Borrow Book")
            print("4. Return Book")
            print("5. Exit")

            choice = input("Select an option: ")

            if choice == "1":
                self.add_book()

            elif choice == "2":
                self.library.show_books()

            elif choice == "3":
                self.borrow_book()

            elif choice == "4":
                self.return_book()

            elif choice == "5":
                print("Exiting program. Goodbye!")
                break

            else:
                print("Invalid option. Please try again.")

    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        self.library.add_book(book_id, title, author)

    def borrow_book(self):
        book_id = input("Enter Book ID to borrow: ")
        self.library.borrow_book(book_id)

    def return_book(self):
        book_id = input("Enter Book ID to return: ")
        self.library.return_book(book_id)