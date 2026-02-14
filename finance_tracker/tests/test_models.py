import pytest
from finance_tracker.core.models import Category, Transaction, Budget

def test_category_methods():
    c1 = Category(id=1, name="Salary", type="INCOME", created_at="2023-01-01")
    assert c1.is_income() is True
    assert c1.is_expense() is False

    c2 = Category(id=2, name="Groceries", type="EXPENSE", created_at="2023-01-01")
    assert c2.is_income() is False
    assert c2.is_expense() is True

def test_transaction_validation():
    # Helper to create valid
    t = Transaction(1, "2023-01-01", 100.0, 1, "Desc", "2023-01-01")
    assert t.amount == 100.0

    # Negative amount should fail
    with pytest.raises(ValueError):
        Transaction(1, "2023-01-01", -50.0, 1, "Desc", "2023-01-01")

def test_budget_validation():
    # Valid
    b = Budget(1, 1, 500.0, "MONTHLY", "2023-01-01")
    assert b.amount == 500.0

    # Negative
    with pytest.raises(ValueError):
        Budget(1, 1, -100.0, "MONTHLY", "2023-01-01")
