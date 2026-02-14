import sys
from rich.console import Console
from rich.panel import Panel

from finance_tracker.core.database import db
from finance_tracker.core.repositories import TransactionRepository, CategoryRepository, BudgetRepository
from finance_tracker.core.services import TransactionService, BudgetService, AnalyticsService
from finance_tracker.antigravity.dispatcher import EventDispatcher
from finance_tracker.cli.commands import CLICommands

console = Console()

def run_menu():
    # Dependency Injection (Manual for now, or use Container)
    dispatcher = EventDispatcher()
    
    # Repos
    trans_repo = TransactionRepository()
    cat_repo = CategoryRepository()
    bud_repo = BudgetRepository()
    
    # Services
    trans_service = TransactionService(trans_repo, cat_repo, bud_repo, dispatcher)
    bud_service = BudgetService(bud_repo, dispatcher)
    analytics_service = AnalyticsService(trans_repo, cat_repo)
    
    # Commands
    commands = CLICommands(trans_service, bud_service, analytics_service)
    
    while True:
        console.print(Panel.fit("[bold cyan]Finance Tracker CLI[/bold cyan]", border_style="blue"))
        console.print("1. Add Transaction")
        console.print("2. View Transactions")
        console.print("3. Set Budget")
        console.print("4. View Budgets")
        console.print("5. Exit")
        
        choice = input("\nSelect an option: ")
        
        if choice == "1":
            commands.add_transaction()
        elif choice == "2":
            commands.view_transactions()
        elif choice == "3":
            commands.set_budget()
        elif choice == "4":
            commands.view_budgets()
        elif choice == "5":
            console.print("[bold green]Goodbye![/bold green]")
            sys.exit(0)
        else:
            console.print("[bold red]Invalid choice. Please try again.[/bold red]")
        
        console.print("\n") # Spacer

if __name__ == "__main__":
    run_menu()
