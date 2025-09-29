from library.models import Book

def test_book_creation():
    b = Book("123", "Python 101", "Ali", 3)
    assert b.title == "Python 101"
    assert b.available_copies == 3
