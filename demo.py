
"""
Finance Tracker Demo Script
---------------------------
This script demonstrates the programmatic usage of the Finance Tracker API.
It shows how to:
1. Initialize the Service Layer
2. Create Transactions
3. Set Budgets
4. Generate Reports
5. Export Data
"""
import sys
import os
from datetime import datetime

# Add project root to path
sys.path.append(os.getcwd())

from finance_tracker.core.repositories import TransactionRepository, CategoryRepository, BudgetRepository
from finance_tracker.core.services import TransactionService, BudgetService, AnalyticsService
from finance_tracker.antigravity.dispatcher import EventDispatcher
from finance_tracker.reports.charts import ChartGenerator
from finance_tracker.reports.forecasting import MovingAverageForecaster
from finance_tracker.utils.exporter import export_transactions_json
from finance_tracker.utils.logger import setup_logger

logger = setup_logger("demo")

def run_demo():
    print("🚀 Starting Finance Tracker Demo...")
    
    # 1. Setup Dependencies
    dispatcher = EventDispatcher()
    trans_repo = TransactionRepository()
    cat_repo = CategoryRepository()
    bud_repo = BudgetRepository()
    
    trans_service = TransactionService(trans_repo, cat_repo, bud_repo, dispatcher)
    budget_service = BudgetService(bud_repo, dispatcher)
    analytics_service = AnalyticsService(trans_repo, cat_repo)
    
    # 2. Add some Data
    print("\n📝 Adding Transactions...")
    try:
        t1 = trans_service.add_transaction(
            date=datetime.now().strftime("%Y-%m-%d"),
            amount=150.00,
            category_id=1, # Assuming 1 is Groceries/Food
            description="Weekly Groceries"
        )
        print(f"   Created: {t1}")
        
        t2 = trans_service.add_transaction(
            date=datetime.now().strftime("%Y-%m-%d"),
            amount=1200.00,
            category_id=3, # Assuming 3 is Rent/Utilities
            description="Monthly Rent"
        )
        print(f"   Created: {t2}")
    except Exception as e:
        print(f"   Error adding transaction: {e}")

    # 3. Set a Budget
    print("\n💰 Setting Budget...")
    try:
        budget_service.set_budget(category_id=1, amount=500.00, period="monthly")
        print("   Budget set for Category 1: $500.00")
    except Exception as e:
        print(f"   Error setting budget: {e}")

    # 4. Analytics
    print("\n📊 Running Analytics...")
    summary = analytics_service.get_spending_by_category()
    total_spent = sum(summary.values())
    print(f"   Total Spending: ${total_spent:.2f}")
    print(f"   Breakdown: {summary}")
    
    # 5. Forecasting
    print("\n🔮 Generating Forecast...")
    forecaster = MovingAverageForecaster()
    try:
        # Extract amounts for forecasting
        amounts = [t.amount for t in trans_repo.get_all()]
        prediction = forecaster.predict(amounts, steps=30)
        # Just show the next predicted value if available
        if prediction:
            print(f"   Predicted trend next value: ${prediction[0]:.2f}")
        else:
             print("   Not enough data for forecast.")
    except Exception as e:
        print(f"   Forecast unavailable: {e}")

    # 6. Generate Charts
    print("\n📈 Generating Charts...")
    chart_gen = ChartGenerator()
    try:
        data_for_pie = summary # From analytics service
        chart_gen.generate_pie_chart(
            data_for_pie, 
            title="Spending Distribution", 
            filename="spending_pie.png"
        )
        print(f"   Charts saved to {chart_gen.export_dir}")
    except TypeError as e:
         print(f"   Chart generation error: {e}")

    # 7. Export Data
    print("\n💾 Exporting Data...")
    export_transactions_json(trans_repo.get_all(), "exports/demo_export.json")
    print("   Data exported to exports/demo_export.json")

    print("\n✅ Demo Complete!")

if __name__ == "__main__":
    run_demo()
