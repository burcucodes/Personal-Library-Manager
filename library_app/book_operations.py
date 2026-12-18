"""
Mini Project: Personal Library Manager
Covers: Errors & Exceptions (try/except), Modules & Packages, File I/O, JSON, CSV, the os module, and (as a bonus) the requests module.

🎯 Goal
You will build a console program that manages a personal book collection. Unlike your earlier projects, this one must be split across multiple files organized as a proper Python package, and all of your data must be saved to disk — so it's still there the next time you run the program.

By the end, your program should let the user:

Add a new book (title, author, year, genre)
View all books in the library
Search for a book by title or author
Delete a book
Export the library to a CSV file
Import books from a CSV file
(Bonus) Look up a book's details automatically from an online API


"""
DEFAULT_HEADERS = {"title": 40, "author": 40, "year": 8, "genre": 30}


def write_header(headers=DEFAULT_HEADERS):
    if not headers:
        return

    # Writing total character number
    total_character = 7 + sum(val + 1 for val in headers.values())
    print("-" * total_character)

    print("|", end="")
    print(f"{'ID':^5}", end="|")

    for key, val in headers.items():
        label = str(key)[:val]
        print(f"{label:^{val}}", end="|")

    print()
    print("-" * total_character)


def write_book(book_id, book, headers=DEFAULT_HEADERS):

    # Writing total character number
    total_character = 7 + sum(val + 1 for val in headers.values())
    
    print("|", end="")
    print(f"{str(book_id)[:5]:^5}", end="|")
    
    for key, val in headers.items():
        value = str(book.get(key, ""))[:val]
        print(f"{value:^{val}}", end="|")
    print()
    print("-" * total_character)

def view_books(books):
    try:
        if len(books) > 0:
            write_header()
            for bookid, book in enumerate(books, start=1):
                write_book(bookid, book)
        else:
            print("Book list is empty.")
    except Exception as e:
        print("An Error Occurred: ", e)
        return False
    

def add_book(books=None, file_handler=None):
    if books is None:
        books = []

    try:
        title = input("Enter the book's title: ").strip()
        if not title:
            raise ValueError("Book title cannot be empty.")

        normalized_title = title.lower()

        # Check within the existing list of books (based on title)
        if any(
            str(item.get("title", "")).strip().lower() == normalized_title
            for item in books
        ):
            raise ValueError("This book already exists in the current list.")

        # 2) API check (if applicable)
        # if api_lookup.lookup_book(title) is not None:
        #     raise ValueError("This book already exists in API records.")

        author = input("Enter the book's author: ").strip()
        normalized_author = author.lower()

        # Optional: Make the check for identical title + identical author even stricter
        # if any(
        #     str(item.get("title", "")).strip().lower() == normalized_title
        #     and str(item.get("author", "")).strip().lower() == normalized_author
        #     for item in books
        # ):
        #     raise ValueError("This book by the same author already exists.")

        publish_year = input("Enter the book's publish year: ").strip()
        genre = input("Enter the book's genre: ").strip()

        if publish_year:
            publish_year = int(publish_year)

        book = {
            "title": title,
            "author": author,
            "year": publish_year,
            "genre": genre,
        }
        books.append(book)

        if file_handler is not None:
            file_handler.file_save(books)

        print("Book added successfully.")
        return books

    except ValueError as e:
        print(f"Validation error: {e}")
        return books

# if __name__ == "__main__" :
#     books =[
#             {"title":"Son Ada", "author":"Zülfü Livaneli", "year":2000,"genre":"nowel"},
#             {"title":"Son Ada 2", "author":"Zülfü Livaneli", "year":2002,"genre":"nowel"},
#             {"title": "1984", "author": "George Orwell", "year": 1949, "genre":"nowel"},
#             {"title": "Animal Farm", "author": "George Orwell", "year": 1945, "genre":"nowel"},
#             {"title": "Brave New World", "author": "Aldous Huxley", "year": 1932, "genre":"nowel"},
#             {"title": "The Hobbit", "author": "J.R.R. Tolkien", "year": 1937, "genre":"nowel"},
#             {"title": "Dune", "author": "Frank Herbert", "year": 1965, "genre":"nowel"},
#         ]
#     view_books(books)
#     while ending_program:
#         add_book(books)
#         view_books(books)
#         if input("Do you want to exit program (y/n): ").lower == "y" :
#             break
#     input("Good bye....")






    #ALTAN:

def search_books(books):
    """Kullanıcıdan arama terimi alır ve başlık veya yazara göre (büyük/küçük harf duyarsız) eşleşen kitapları yazdırır."""
    if not books:
        print("Library is empty. Nothing to search.")
        return

    term = input("Enter title or author to search: ").strip().lower()
    if not term:
        print("Search term cannot be empty.")
        return

    matches = [
        book for book in books
        if term in book["title"].lower() or term in book["author"].lower()
    ]

    if not matches:
        print(f"No books found matching '{term}'.")
        return

    print(f"\n--- Search Results ({len(matches)} found) ---")
    for book in matches:
        print(f"{book['title']:<20} {book['author']:<20} {book['year']:<6} {book['genre']}")


def delete_book(books):
    """Kullanıcıdan kitap başlığı alır ve eşleşen kitabı listeden siler."""
    if not books:
        print("Library is empty. Nothing to delete.")
        return

    title_to_delete = input("Enter the title of the book to delete: ").strip().lower()
    if not title_to_delete:
        print("Title cannot be empty.")
        return

    for book in books:
        if book["title"].lower() == title_to_delete:
            books.remove(book)
            print(f"'{book['title']}' has been deleted.")
            return

    print(f"Book '{title_to_delete}' was not found in the library.")

#TEST BOLUMU:

# test_books = [
#     {"title": "Dune", "author": "Frank Herbert", "year": 1965, "genre": "Science Fiction"},
#     {"title": "1984", "author": "George Orwell", "year": 1949, "genre": "Dystopian"},
# ]
# search_books(test_books)
# delete_book(test_books)
# print("Kalan kitaplar:", test_books)
