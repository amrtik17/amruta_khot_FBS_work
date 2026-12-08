#Q1


class Book:
    def __init__(self, bid, name, price, author):
        self.bid = bid
        self.name = name
        self.price = price
        self.author = author


# Dictionary to store book details
books = {}


def add_book():
    bid = int(input("Enter Book ID: "))

    if bid in books:
        print("Book ID already exists!")
        return

    name = input("Enter Book Name: ")
    price = float(input("Enter Book Price: "))
    author = input("Enter Author Name: ")

    b = Book(bid, name, price, author)

    books[bid] = {
        "Name": b.name,
        "Price": b.price,
        "Author": b.author
    }

    print("Book added successfully!")


def delete_book():
    bid = int(input("Enter Book ID to delete: "))

    if bid in books:
        del books[bid]
        print("Book deleted successfully!")
    else:
        print("Book not found!")


def display_books():
    if not books:
        print("No books available!")
    else:
        print("\n--- All Book Details ---")

        for bid, details in books.items():
            print("Book ID:", bid)
            print("Book Name:", details["Name"])
            print("Book Price:", details["Price"])
            print("Author:", details["Author"])
            print("------------------------")


def search_book():
    bid = int(input("Enter Book ID to search: "))

    if bid in books:
        print("\nBook Found!")
        print("Book ID:", bid)
        print("Book Name:", books[bid]["Name"])
        print("Book Price:", books[bid]["Price"])
        print("Author:", books[bid]["Author"])
    else:
        print("Book not found!")


# Menu-driven program
while True:
    print("\n===== BOOK MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Delete Book by ID")
    print("3. Display All Books")
    print("4. Search Book by ID")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_book()

    elif choice == 2:
        delete_book()

    elif choice == 3:
        display_books()

    elif choice == 4:
        search_book()

    elif choice == 5:
        print("Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")
