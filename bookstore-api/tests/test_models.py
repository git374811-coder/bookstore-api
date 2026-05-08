
import pytest
from bookstore_api.models import Book, Author

@pytest.fixture
def book():
    return Book(title="Test Title", author_id=1)

@pytest.fixture
def author():
    return Author(name="Test Author")

def test_book_init(book):
    assert book.title == "Test Title"
    assert book.author_id == 1

def test_author_init(author):
    assert author.name == "Test Author"

def test_book_str(book):
    assert str(book) == "Book: Test Title (by Test Author)"

def test_author_str(author):
    assert str(author) == "Author: Test Author"
