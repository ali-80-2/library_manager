from datetime import date, timedelta
from library.models import Loan

def test_loan_creation_and_return():
    borrow_date = date.today()
    due_date = borrow_date + timedelta(days=7)

    loan = Loan("l1", "123", "u1", borrow_date, due_date)

    # بررسی اولیه
    assert loan.is_active() == True
    assert loan.returned_date is None

    # تست برگشت دادن کتاب
    loan.mark_returned()
    assert loan.is_active() == False
    assert loan.returned_date is not None
