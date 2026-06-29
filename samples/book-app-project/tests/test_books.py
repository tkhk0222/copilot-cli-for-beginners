import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
import books
from books import Book, BookCollection, get_book_statistics


@pytest.fixture(autouse=True)
def use_temp_data_file(tmp_path, monkeypatch):
    """Use a temporary data file for each test."""
    temp_file = tmp_path / "data.json"
    temp_file.write_text("[]")
    monkeypatch.setattr(books, "DATA_FILE", str(temp_file))


def test_add_book():
    collection = BookCollection()
    initial_count = len(collection.books)
    collection.add_book("1984", "George Orwell", 1949)
    assert len(collection.books) == initial_count + 1
    book = collection.find_book_by_title("1984")
    assert book is not None
    assert book.author == "George Orwell"
    assert book.year == 1949
    assert book.read is False

def test_mark_book_as_read():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)
    result = collection.mark_as_read("Dune")
    assert result is True
    book = collection.find_book_by_title("Dune")
    assert book.read is True

def test_mark_book_as_read_invalid():
    collection = BookCollection()
    result = collection.mark_as_read("Nonexistent Book")
    assert result is False

def test_remove_book():
    collection = BookCollection()
    collection.add_book("The Hobbit", "J.R.R. Tolkien", 1937)
    result = collection.remove_book("The Hobbit")
    assert result is True
    book = collection.find_book_by_title("The Hobbit")
    assert book is None

def test_remove_book_invalid():
    collection = BookCollection()
    result = collection.remove_book("Nonexistent Book")
    assert result is False


def test_list_books_returns_copy():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)

    listed_books = collection.list_books()
    listed_books.clear()

    assert len(collection.books) == 1


def test_get_book_statistics():
    stats = get_book_statistics(
        [
            Book("The Hobbit", "J.R.R. Tolkien", 1937, read=True),
            Book("Dune", "Frank Herbert", 1965, read=False),
            Book("Project Hail Mary", "Andy Weir", 2021, read=True),
        ]
    )

    assert stats["total_count"] == 3
    assert stats["read_count"] == 2
    assert stats["unread_count"] == 1
    assert stats["oldest_book"].title == "The Hobbit"
    assert stats["newest_book"].title == "Project Hail Mary"


def test_get_book_statistics_empty_list():
    stats = get_book_statistics([])

    assert stats == {
        "total_count": 0,
        "read_count": 0,
        "unread_count": 0,
        "oldest_book": None,
        "newest_book": None,
    }


def test_search_books_matches_title_partial_case_insensitive():
    collection = BookCollection()
    collection.add_book("The Hobbit", "J.R.R. Tolkien", 1937)
    collection.add_book("Dune", "Frank Herbert", 1965)

    result = collection.search_books("hob")

    assert len(result) == 1
    assert result[0].title == "The Hobbit"


def test_search_books_matches_author_partial_case_insensitive():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)
    collection.add_book("1984", "George Orwell", 1949)

    result = collection.search_books("HERB")

    assert len(result) == 1
    assert result[0].author == "Frank Herbert"


def test_search_books_no_match_returns_empty_list():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)

    result = collection.search_books("asimov")

    assert result == []


def test_search_books_empty_query_returns_empty_list():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)

    result = collection.search_books("   ")

    assert result == []


def test_casefold_matching_for_title_and_author():
    collection = BookCollection()
    collection.add_book("Straße", "Groß", 2020)

    title_book = collection.find_book_by_title("STRASSE")
    author_books = collection.find_by_author("GROSS")

    assert title_book is not None
    assert title_book.title == "Straße"
    assert len(author_books) == 1
    assert author_books[0].author == "Groß"


def test_rate_book_updates_rating():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)

    result = collection.rate_book("Dune", 5)

    assert result is True
    book = collection.find_book_by_title("Dune")
    assert book is not None
    assert book.rating == 5


def test_rate_book_invalid_rating_raises_error():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)

    with pytest.raises(ValueError):
        collection.rate_book("Dune", 6)


def test_rate_book_nonexistent_title_returns_false():
    collection = BookCollection()

    result = collection.rate_book("Unknown", 3)

    assert result is False


def test_review_book_updates_and_overwrites_review():
    collection = BookCollection()
    collection.add_book("Dune", "Frank Herbert", 1965)

    first_result = collection.review_book("Dune", "Great world-building.")
    second_result = collection.review_book("Dune", "Masterpiece.")

    assert first_result is True
    assert second_result is True
    book = collection.find_book_by_title("Dune")
    assert book is not None
    assert book.review == "Masterpiece."


def test_review_book_nonexistent_title_returns_false():
    collection = BookCollection()

    result = collection.review_book("Unknown", "Nice")

    assert result is False


def test_load_books_backward_compatible_without_rating_and_review(tmp_path, monkeypatch):
    temp_file = tmp_path / "legacy_data.json"
    temp_file.write_text(
        '[{"title":"Legacy","author":"Author","year":2000,"read":false}]',
        encoding="utf-8",
    )
    monkeypatch.setattr(books, "DATA_FILE", str(temp_file))

    collection = BookCollection()

    assert len(collection.books) == 1
    loaded = collection.books[0]
    assert loaded.title == "Legacy"
    assert loaded.rating is None
    assert loaded.review == ""
