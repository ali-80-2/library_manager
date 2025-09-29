from library.models import Book, User, Library

def test_library_workflow():
    lib = Library()

    # ساخت کتاب و کاربر
    book = Book("123", "Python Basics", "John Doe", 2023)
    user = User("u1", "Reza", "reza@example.com")

    lib.add_book(book)
    lib.add_user(user)

    # تست امانت
    loan = lib.loan_book("l1", "123", "u1", days=14)
    assert loan.book_isbn == "123"
    assert loan.user_id == "u1"
    assert loan.is_active()

    # تست برگشت
    lib.return_book("l1")
    assert loan.is_active() == False

