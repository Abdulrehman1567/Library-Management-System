# LIBRARY MANAGEMENT SYSTEM
# Features: Add Book, View Books, Search Book

def display_menu():
    print("\n LIBRARY MENU ")
    print("1. Add Book ")
    print("2. View All Books ")
    print("3. Search Book ")
    print("4. Issue Book ")
    print("5. Return Book ")
    print("6. Count Issued Books ")
    print("7. List Issued Books ")
    print("8. Delete Book ")        
    print("9. Exit")


def add_book():
    book = input("Enter book title : ")
    with open("library.txt", "a") as file:
        file.write(f"{book} | Available\n")
    print(f"OK '{book}' added to library.")


def view_books():
    try:
        with open("library.txt", "r") as file:
            books = file.readlines()
            if books:
                print("\n All Books ")
                for book in books:
                    print(book.strip())
            else:
                print(" No books found.")
    except FileNotFoundError:
        print("Error 'library.txt' file not found!")


def search_book():
    keyword = input("Enter book title to search: ").lower()
    found = False

    try:
        with open("library.txt", "r") as file:
            books = file.readlines()
            for book in books:
                if keyword in book.lower():
                    print(f"Ok Book Found: {book.strip()}")
                    found = True
                    break
            if not found:
                print("Error Book not found.")
    except FileNotFoundError:
        print("Error 'library.txt' file not found!")


def issue_book():
    title = input("Enter book title to issue: ").lower()
    found = False
    updated_books = []

    try:
        with open("library.txt", "r") as file:
            books = file.readlines()

        for book in books:
            book_parts = book.strip().split(" | ")
            if len(book_parts) == 2:
                name, status = book_parts

                if title == name.lower() and status.lower() == "available":
                    person_name = input("Enter person name: ")
                    cnic = input("Enter CNIC (e.g., 12345-6789012-3): ")

                    updated_books.append(f"{name} | Issued | Name: {person_name} | CNIC: {cnic}\n")
                    found = True
                    print(f"Book '{name}' has been issued to {person_name} (CNIC: {cnic}).")
                else:
                    updated_books.append(book + "\n")
            else:
                updated_books.append(book + "\n")

        with open("library.txt", "w") as file:
            file.writelines(updated_books)

        if not found:
            print("Book not found or already issued.")

    except FileNotFoundError:
        print("Error: 'library.txt' file not found!")


def return_book():
    title = input("Enter book title to return: ").lower()
    found = False
    updated_books = []

    try:
        with open("library.txt", "r") as file:
            books = file.readlines()

        for book in books:
            if "|" in book:
                parts = book.strip().split(" | ")
                name = parts[0]
                status = parts[1].lower()

                if title == name.lower() and status == "issued":
                    updated_books.append(f"{name} | Available\n")
                    found = True
                    print(f"Book '{name}' has been returned successfully.")
                else:
                    updated_books.append(book)
            else:
                updated_books.append(book)

        with open("library.txt", "w") as file:
            file.writelines(updated_books)

        if not found:
            print("Book not found or it was not issued.")

    except FileNotFoundError:
        print("Error: 'library.txt' file not found!")


def count_issued_books():
    count = 0

    try:
        with open("library.txt", "r") as file:
            books = file.readlines()

            for book in books:
                if " | Issued" in book:
                    count += 1

        print(f"Total books issued: {count}")

    except FileNotFoundError:
        print("Error: 'library.txt' file not found!")


def list_issued_books():
    try:
        with open("library.txt", "r") as file:
            books = file.readlines()
            found = False
            print("\nIssued Books List:\n")

            for book in books:
                if " | Issued" in book:
                    print(book.strip())
                    found = True

            if not found:
                print("No books are currently issued.")

    except FileNotFoundError:
        print("Error: 'library.txt' file not found!")


def delete_book():
    title = input("Enter book title to delete: ").lower()
    found = False
    updated_books = []

    try:
        with open("library.txt", "r") as file:
            books = file.readlines()

        for book in books:
            name = book.strip().split(" | ")[0].lower()
            if title == name:
                found = True
                print(f"Book '{name}' has been deleted.")
                continue
            else:
                updated_books.append(book)

        with open("library.txt", "w") as file:
            file.writelines(updated_books)

        if not found:
            print("Book not found.")

    except FileNotFoundError:
        print("Error: 'library.txt' file not found!")


def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-9): ")

        if choice == '1':
            add_book()
        elif choice == '2':
            view_books()
        elif choice == '3':
            search_book()
        elif choice == '4':
            issue_book()
        elif choice == '5':
            return_book()
        elif choice == '6':
            count_issued_books()
        elif choice == '7' :
            list_issued_books()
        elif choice == '8' :
            delete_book()
        elif choice == '9' :
            print(" Exiting... Goodbye!")
            break
        else:
            print("Error Invalid choice. Try again.")


main()
