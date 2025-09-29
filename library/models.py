class Book:
    def __init__(self, isbn, title, author, total_copies):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies

    def __str__(self):
        return f"{self.title} by {self.author} ({self.available_copies}/{self.total_copies} available)"
class User:
    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email

    def __str__(self):
        return f"{self.user_id}: {self.name} ({self.email})"
from datetime import date

class Loan:
    def __init__(self, loan_id, book_isbn, user_id, borrow_date, due_date, returned_date=None):
        self.loan_id = loan_id
        self.book_isbn = book_isbn
        self.user_id = user_id
        self.borrow_date = borrow_date
        self.due_date = due_date
        self.returned_date = returned_date

    def mark_returned(self, returned_date=None):
        """علامت زدن کتاب به عنوان برگشتی"""
        self.returned_date = returned_date or date.today()

    def is_active(self):
        """بررسی اینکه هنوز کتاب برگشت داده نشده"""
        return self.returned_date is None

    def __str__(self):
        status = "Active" if self.is_active() else f"Returned on {self.returned_date}"
        return f"Loan[{self.loan_id}] Book:{self.book_isbn} User:{self.user_id} {status}"
from datetime import date, timedelta

class Library:
    def __init__(self):
        self.books = {}
        self.users = {}
        self.loans = {}

    def add_book(self, book):
        self.books[book.isbn] = book

    def add_user(self, user):
        self.users[user.user_id] = user

    def loan_book(self, loan_id, book_isbn, user_id, days=7):
        if book_isbn not in self.books:
            raise ValueError("کتاب موجود نیست")
        if user_id not in self.users:
            raise ValueError("کاربر موجود نیست")

        borrow_date = date.today()
        due_date = borrow_date + timedelta(days=days)
        loan = Loan(loan_id, book_isbn, user_id, borrow_date, due_date)
        self.loans[loan_id] = loan
        return loan

    def return_book(self, loan_id):
        if loan_id not in self.loans:
            raise ValueError("امانت پیدا نشد")
        self.loans[loan_id].mark_returned()
