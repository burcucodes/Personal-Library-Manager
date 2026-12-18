
import os

from library_app.book_operations import (
    add_book,
    view_books,
    search_books,
    delete_book
)

from library_app.file_handler import (
    load_library,
    save_library,
    export_to_csv,
    import_from_csv
)

from library_app.api_lookup import lookup_book


# File paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

DATA_FILE = os.path.join(DATA_DIR, "library.json")
CSV_FILE = os.path.join(DATA_DIR, "library.csv")


def main_menu():
    print("\n===== PERSONAL LIBRARY MANAGER =====")
    print("1. Add a book")
    print("2. View all books")
    print("3. Search books")
    print("4. Delete a book")
    print("5. Export library to CSV")
    print("6. Import books from CSV")
    print("7. Search book using Open Library API (Bonus)")
    print("8. Exit")

    choice = input("Choose an option (1-8): ").strip()
    return choice


def main():
    # Create data directory if it does not exist
    os.makedirs(DATA_DIR, exist_ok=True)

    # Load books when the program starts
    books = load_library(DATA_FILE)

    print(f"\nWelcome! {len(books)} book(s) loaded.")

    while True:
        choice = main_menu()

        if choice == "1":
            old_length = len(books)
            books = add_book(books)

            if len(books) > old_length:
                save_library(DATA_FILE, books)

        elif choice == "2":
            view_books(books)

        elif choice == "3":
            search_books(books)

        elif choice == "4":
            old_length = len(books)
            delete_book(books)

            if len(books) < old_length:
                save_library(DATA_FILE, books)

        elif choice == "5":
            export_to_csv(CSV_FILE, books)

        elif choice == "6":
            imported_books = import_from_csv(CSV_FILE)

            if imported_books:
                books.extend(imported_books)
                save_library(DATA_FILE, books)
                print(
                    f"{len(imported_books)} book(s) imported successfully."
                )
            else:
                print("No books were imported.")

        elif choice == "7":
            title = input("Enter book title: ").strip()

            if not title:
                print("Book title cannot be empty.")
                continue

            book = lookup_book(title)

            if book is not None:
                print("\nBook found:")
                view_books([book])
            else:
                print("No book information found.")

        elif choice == "8":
            save_library(DATA_FILE, books)
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
