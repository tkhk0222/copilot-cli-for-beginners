import json
from dataclasses import dataclass, asdict
from typing import List, Optional

DATA_FILE = "data.json"


@dataclass
class Book:
    title: str
    author: str
    year: int
    read: bool = False
    rating: Optional[int] = None
    review: str = ""


def get_book_statistics(books: List[Book]) -> dict[str, int | Book | None]:
    """Return summary statistics for a list of books."""
    if not books:
        return {
            "total_count": 0,
            "read_count": 0,
            "unread_count": 0,
            "oldest_book": None,
            "newest_book": None,
        }

    read_count = sum(1 for book in books if book.read)

    return {
        "total_count": len(books),
        "read_count": read_count,
        "unread_count": len(books) - read_count,
        "oldest_book": min(books, key=lambda book: book.year),
        "newest_book": max(books, key=lambda book: book.year),
    }


class BookCollection:
    def __init__(self) -> None:
        self.books: List[Book] = []
        self.load_books()

    def load_books(self) -> None:
        """Load books from the JSON file if it exists."""
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.books = [Book(**b) for b in data]
        except FileNotFoundError:
            self.books = []
        except json.JSONDecodeError:
            print(
                "Warning: data.json is corrupted. "
                "Starting with empty collection."
            )
            self.books = []

    def save_books(self) -> None:
        """Save the current book collection to JSON."""
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump([asdict(b) for b in self.books], f, indent=2)

    def add_book(self, title: str, author: str, year: int) -> Book:
        book = Book(title=title, author=author, year=year)
        self.books.append(book)
        self.save_books()
        return book

    def list_books(self) -> List[Book]:
        return list(self.books)

    def find_book_by_title(self, title: str) -> Optional[Book]:
        for book in self.books:
            if book.title.casefold() == title.casefold():
                return book
        return None

    def mark_as_read(self, title: str) -> bool:
        book = self.find_book_by_title(title)
        if book:
            book.read = True
            self.save_books()
            return True
        return False

    def remove_book(self, title: str) -> bool:
        """Remove a book by title."""
        book = self.find_book_by_title(title)
        if book:
            self.books.remove(book)
            self.save_books()
            return True
        return False

    def find_by_author(self, author: str) -> List[Book]:
        """Find all books by a given author."""
        return [b for b in self.books if b.author.casefold() == author.casefold()]

    def search_books(self, query: str) -> List[Book]:
        """Search books by title or author with case-insensitive partial matching."""
        normalized_query = query.strip().casefold()
        if not normalized_query:
            return []

        return [
            book for book in self.books
            if normalized_query in book.title.casefold()
            or normalized_query in book.author.casefold()
        ]

    def rate_book(self, title: str, rating: int) -> bool:
        if rating < 1 or rating > 5:
            raise ValueError("Rating must be between 1 and 5.")

        book = self.find_book_by_title(title)
        if book:
            book.rating = rating
            self.save_books()
            return True
        return False

    def review_book(self, title: str, review: str) -> bool:
        book = self.find_book_by_title(title)
        if book:
            book.review = review.strip()
            self.save_books()
            return True
        return False
