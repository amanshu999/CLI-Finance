import pytest
import sqlite3
from finance_tracker.core.repositories import CategoryRepository, TransactionRepository, BudgetRepository
from finance_tracker.core.database import db, settings

# Use an in-memory test database or re-init the file based DB?
# Re-init file based DB is safer for persistence checks but slower.
# Let's use the actual DB configured in settings but maybe a test path?
# For simplicity with current config, we'll use the main DB path but ensure we clean up or 
# ideally, use a separate test DB. 
# Modifying settings at runtime for tests is a good practice.

@pytest.fixture(scope="module")
def setup_db():
    # Use a temporary test database
    original_db_path = db.db_path
    test_db_to_use = "test_finance.db"
    db.db_path = test_db_to_use
    
    # Init schema
    with open("finance_tracker/core/schema.sql", "r") as f:
        schema = f.read()
    
    with db.get_connection() as conn:
        conn.executescript(schema)
        
    yield db
    
    # Cleanup
    import os
    import time
    
    # Close any lingering connections in db (though manager doesn't hold them, 
    # we ensure the connection from setup is closed by context manager exit above)
    
    try:
        if os.path.exists(test_db_to_use):
            for _ in range(3):
                try:
                    os.remove(test_db_to_use)
                    break
                except PermissionError:
                    time.sleep(0.1)
    except Exception:
        pass # Ignore cleanup errors in tests
    db.db_path = original_db_path

def test_category_repository(setup_db):
    repo = CategoryRepository()
    
    # Create
    cat = repo.create("Test Category", "EXPENSE")
    assert cat.id is not None
    assert cat.name == "Test Category"
    
    # Get by ID
    fetched = repo.get_by_id(cat.id)
    assert fetched == cat
    
    # Get by Name
    named = repo.get_by_name("Test Category")
    assert named == cat
    
    # Get All (includes seed data)
    all_cats = repo.get_all()
    assert len(all_cats) >= 5 # 4 seeded + 1 new

def test_transaction_repository(setup_db):
    cat_repo = CategoryRepository()
    trans_repo = TransactionRepository()
    
    # Need a category first
    cat = cat_repo.create("Trans Cat", "EXPENSE")
    
    # Add Transaction
    trans = trans_repo.add("2023-01-01", 100.50, cat.id, "Test Trans")
    assert trans.id is not None
    assert trans.amount == 100.50
    
    # Get All
    all_trans = trans_repo.get_all()
    assert len(all_trans) >= 1
    assert all_trans[0].description == "Test Trans"

def test_budget_repository(setup_db):
    cat_repo = CategoryRepository()
    bud_repo = BudgetRepository()
    
    cat = cat_repo.create("Budget Cat", "EXPENSE")
    
    # Set Budget
    budget = bud_repo.set_budget(cat.id, 500.0)
    assert budget.amount == 500.0
    
    # Update Budget
    updated = bud_repo.set_budget(cat.id, 600.0)
    assert updated.amount == 600.0
    
    # Get Budget
    fetched = bud_repo.get_by_category(cat.id)
    assert fetched.amount == 600.0
