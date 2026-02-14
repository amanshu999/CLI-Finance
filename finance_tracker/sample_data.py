import random
from datetime import datetime, timedelta
from finance_tracker.core.repositories import TransactionRepository, CategoryRepository, BudgetRepository
from finance_tracker.core.services import TransactionService, BudgetService
from finance_tracker.antigravity.dispatcher import EventDispatcher
from finance_tracker.core.config import settings
import logging

# Check if setup_logger is available, else basic config
try:
    from finance_tracker.utils.logger import setup_logger
    logger = setup_logger("sample_data")
except ImportError:
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger("sample_data")

def generate_sample_data():
    logger.info("Starting sample data generation...")
    
    # Initialize Services
    dispatcher = EventDispatcher()
    trans_repo = TransactionRepository()
    cat_repo = CategoryRepository()
    bud_repo = BudgetRepository()
    
    trans_service = TransactionService(trans_repo, cat_repo, bud_repo, dispatcher)
    
    # Get Categories
    categories = cat_repo.get_all()
    cat_map = {c.name: c.id for c in categories}
    
    # Define recurring transactions
    # (Desc, CategoryName, Amount, DayOfMonth(approx))
    monthly_fixed = [
        ("Monthly Salary", "Salary", 5000.0, 1),
        ("Rent Payment", "Rent", 1200.0, 2),
        ("Internet Bill", "Utilities", 60.0, 5),
        ("Electric Bill", "Utilities", 100.0, 15),
    ]
    
    # Random variables
    variable_expenses = [
        ("Weekly Groceries", "Groceries", 100.0, 200.0),
        ("Movie Night", "Entertainment", 30.0, 80.0),
        ("Gas Station", "Transport", 40.0, 60.0),
        ("Coffee", "Entertainment", 5.0, 15.0),
        ("Online Shopping", "Entertainment", 20.0, 150.0)
    ]

    # Generate dates for last 6 months
    today = datetime.now()
    start_date = today - timedelta(days=180)
    
    current_date = start_date
    while current_date <= today:
        # Fixed Daily Events
        day = current_date.day
        
        for desc, cat_name, amount, on_day in monthly_fixed:
            if day == on_day:
                cat_id = cat_map.get(cat_name)
                if cat_id:
                    try:
                        trans_service.add_transaction(
                            current_date.strftime("%Y-%m-%d"),
                            amount,
                            cat_id,
                            desc
                        )
                        logger.debug(f"Added {desc} on {current_date.strftime('%Y-%m-%d')}")
                    except Exception as e:
                        logger.error(f"Failed to add {desc}: {e}")

        # Random Events (30% chance per day)
        if random.random() < 0.3:
            desc, cat_name, min_amt, max_amt = random.choice(variable_expenses)
            cat_id = cat_map.get(cat_name)
            if cat_id:
                amount = round(random.uniform(min_amt, max_amt), 2)
                try:
                    trans_service.add_transaction(
                        current_date.strftime("%Y-%m-%d"),
                        amount,
                        cat_id,
                        desc
                    )
                except Exception as e:
                    logger.error(f"Failed to add {desc}: {e}")

        current_date += timedelta(days=1)

    logger.info("Sample data generation complete.")
