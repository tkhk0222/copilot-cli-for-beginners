import sys
from books import BookCollection


# Global collection instance
collection = BookCollection()


def show_books(books):
    """Display books in a user-friendly format."""
    if not books:
        print("No books found.")
        return

    print("\nYour Book Collection:\n")

    for index, book in enumerate(books, start=1):
        status = "✓" if book.read else " "
        rating = str(book.rating) if book.rating is not None else "N/A"
        review = book.review if book.review else "No review"
        print(
            f"{index}. [{status}] {book.title} by {book.author} ({book.year}) "
            f"| Rating: {rating}/5 | Review: {review}"
        )

    print()


def handle_list() -> None:
    books = collection.list_books()
    show_books(books)


def handle_add() -> None:
    print("\nAdd a New Book\n")

    title = input("Title: ").strip()
    author = input("Author: ").strip()
    year_str = input("Year: ").strip()

    try:
        year = int(year_str) if year_str else 0
        collection.add_book(title, author, year)
        print("\nBook added successfully.\n")
    except ValueError as e:
        print(f"\nError: {e}\n")


def handle_remove() -> None:
    print("\nRemove a Book\n")

    title = input("Enter the title of the book to remove: ").strip()
    collection.remove_book(title)

    print("\nBook removed if it existed.\n")


def handle_find() -> None:
    print("\nFind Books by Author\n")

    author = input("Author name: ").strip()
    books = collection.find_by_author(author)

    show_books(books)


def handle_search() -> None:
    print("\nSearch Books\n")

    query = input("Search by title or author: ").strip()
    books = collection.search_books(query)
    show_books(books)


def handle_rate() -> None:
    print("\nRate a Book\n")

    title = input("Book title: ").strip()
    rating_input = input("Rating (1-5): ").strip()

    try:
        rating = int(rating_input)
        if collection.rate_book(title, rating):
            print("\nRating updated.\n")
        else:
            print("\nBook not found.\n")
    except ValueError as e:
        print(f"\nError: {e}\n")


def handle_review() -> None:
    print("\nReview a Book\n")

    title = input("Book title: ").strip()
    review = input("Review: ").strip()

    if collection.review_book(title, review):
        print("\nReview updated.\n")
        return

    print("\nBook not found.\n")


def show_help():
    print("""
Book Collection Helper

Commands:
  list     - Show all books
  add      - Add a new book
  remove   - Remove a book by title
  find     - Find books by author
  search   - Search books by title or author
  rate     - Set a rating (1-5) for a book
  review   - Set or update a review for a book
  help     - Show this help message
""")


def main():
    if len(sys.argv) < 2:
        show_help()
        return

    command = sys.argv[1].lower()
    command_handlers = {
        "list": handle_list,
        "add": handle_add,
        "remove": handle_remove,
        "find": handle_find,
        "search": handle_search,
        "rate": handle_rate,
        "review": handle_review,
        "help": show_help,
    }

    handler = command_handlers.get(command)
    if handler:
        handler()
        return

    print("Unknown command.\n")
    show_help()


if __name__ == "__main__":
    main()
