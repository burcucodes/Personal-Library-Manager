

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

test_books = [
    {"title": "Dune", "author": "Frank Herbert", "year": 1965, "genre": "Science Fiction"},
    {"title": "1984", "author": "George Orwell", "year": 1949, "genre": "Dystopian"},
]
search_books(test_books)
delete_book(test_books)
print("Kalan kitaplar:", test_books)