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
