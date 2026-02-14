import pytest
from unittest.mock import Mock, call
from finance_tracker.core.services import TransactionService, BudgetService, AnalyticsService
from finance_tracker.core.models import Transaction, Category, Budget

def test_add_transaction_success():
    # Mocks
    trans_repo = Mock()
    cat_repo = Mock()
    bud_repo = Mock()
    dispatcher = Mock()
    
    # Setup
    service = TransactionService(trans_repo, cat_repo, bud_repo, dispatcher)
    
    cat_repo.get_by_id.return_value = Category(1, "Food", "EXPENSE", "2023-01-01")
    expected_trans = Transaction(10, "2023-01-01", 50.0, 1, "Lunch", "2023-01-01")
    trans_repo.add.return_value = expected_trans
    
    # Action
    result = service.add_transaction("2023-01-01", 50.0, 1, "Lunch")
    
    # Assert
    assert result == expected_trans
    trans_repo.add.assert_called_with("2023-01-01", 50.0, 1, "Lunch")
    dispatcher.emit_sync.assert_called_with("transaction.created", transaction=expected_trans)

def test_add_transaction_invalid_category():
    trans_repo = Mock()
    cat_repo = Mock()
    bud_repo = Mock()
    dispatcher = Mock()
    
    service = TransactionService(trans_repo, cat_repo, bud_repo, dispatcher)
    cat_repo.get_by_id.return_value = None
    
    with pytest.raises(ValueError):
        service.add_transaction("2023-01-01", 50.0, 999, "Bad Cat")

def test_set_budget():
    bud_repo = Mock()
    dispatcher = Mock()
    service = BudgetService(bud_repo, dispatcher)
    
    expected_budget = Budget(1, 1, 500.0, "MONTHLY", "2023-01-01")
    bud_repo.set_budget.return_value = expected_budget
    
    result = service.set_budget(1, 500.0)
    
    assert result == expected_budget
    dispatcher.emit_sync.assert_called_with("budget.updated", budget=expected_budget)

def test_analytics_spending():
    trans_repo = Mock()
    cat_repo = Mock()
    service = AnalyticsService(trans_repo, cat_repo)
    
    # Setup Data
    c1 = Category(1, "Food", "EXPENSE", "")
    c2 = Category(2, "Rent", "EXPENSE", "")
    cat_repo.get_all.return_value = [c1, c2]
    
    t1 = Transaction(1, "", 10.0, 1, "", "")
    t2 = Transaction(2, "", 20.0, 1, "", "")
    t3 = Transaction(3, "", 1000.0, 2, "", "")
    trans_repo.get_all.return_value = [t1, t2, t3]
    
    # Action
    result = service.get_spending_by_category()
    
    # Assert
    assert result["Food"] == 30.0
    assert result["Rent"] == 1000.0
