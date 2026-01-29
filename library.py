from file_manager import FileManager

class Library:
    def __init__(self):
        self.data = FileManager.load_data()

    def add_book(self, book_id, title, author):
        # Check if book_id already exists
        for book in self.data["books"]:
            if book["book_id"] == book_id:
                print("Book ID already exists!")
                return
        book = {
            "book_id": book_id,
            "title": title,
            "author": author,
            "is_available": True
        }
        self.data["books"].append(book)
        FileManager.save_data(self.data)
        print("Book added successfully!")

    def show_books(self):
        if not self.data["books"]:
            print("No books available.")
            return
        print("\nBook ID | Title | Status")
        print("----------------------------")
        for book in self.data["books"]:
            status = "Available" if book["is_available"] else "Borrowed"
            print(f"{book['book_id']} | {book['title']} | {status}")

    def borrow_book(self, book_id):
        for book in self.data["books"]:
            if book["book_id"] == book_id:
                if book["is_available"]:
                    book["is_available"] = False
                    FileManager.save_data(self.data)
                    print(f"You borrowed '{book['title']}' successfully!")
                    return
                else:
                    print("Book is already borrowed.")
                    return
        print("Book not found.")

    def return_book(self, book_id):
        for book in self.data["books"]:
            if book["book_id"] == book_id:
                if not book["is_available"]:
                    book["is_available"] = True
                    FileManager.save_data(self.data)
                    print(f"You returned '{book['title']}' successfully!")
                    return
                else:
                    print("This book was not borrowed.")
                    return
        print("Book not found.")
