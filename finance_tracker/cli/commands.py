from datetime import datetime
from typing import Optional
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, FloatPrompt, IntPrompt

from finance_tracker.core.services import TransactionService, BudgetService, AnalyticsService
from finance_tracker.core.models import Category

console = Console()

class CLICommands:
    def __init__(
        self,
        transaction_service: TransactionService,
        budget_service: BudgetService,
        analytics_service: AnalyticsService
    ):
        self.transaction_service = transaction_service
        self.budget_service = budget_service
        self.analytics_service = analytics_service

    def add_transaction(self):
        console.print("[bold green]Add New Transaction[/bold green]")
        
        # Inputs
        date = Prompt.ask("Date (YYYY-MM-DD)", default=datetime.now().strftime("%Y-%m-%d"))
        amount = FloatPrompt.ask("Amount")
        
        # Display categories to choose
        categories = self.transaction_service.category_repo.get_all()
        self._print_categories(categories)
        
        category_id = IntPrompt.ask("Category ID")
        description = Prompt.ask("Description", default="")
        
        try:
            transaction = self.transaction_service.add_transaction(date, amount, category_id, description)
            console.print(f"[bold green]Transaction added successfully! ID: {transaction.id}[/bold green]")
        except Exception as e:
            console.print(f"[bold red]Error adding transaction: {e}[/bold red]")

    def view_transactions(self):
        console.print("[bold blue]Recent Transactions[/bold blue]")
        transactions = self.transaction_service.transaction_repo.get_all(limit=50) # Direct repo access for read list is ok, or add method to service
        
        if not transactions:
            console.print("No transactions found.")
            return

        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("ID", style="dim", width=4)
        table.add_column("Date", width=12)
        table.add_column("Category ID", justify="right")
        table.add_column("Amount", justify="right")
        table.add_column("Description")

        for t in transactions:
            table.add_row(
                str(t.id),
                t.date,
                str(t.category_id),
                f"${t.amount:.2f}",
                t.description or ""
            )

        console.print(table)

    def set_budget(self):
        console.print("[bold green]Set Budget[/bold green]")
        
        categories = self.transaction_service.category_repo.get_all()
        self._print_categories(categories)
        
        category_id = IntPrompt.ask("Category ID")
        amount = FloatPrompt.ask("Monthly Budget Amount")
        
        try:
            budget = self.budget_service.set_budget(category_id, amount)
            console.print(f"[bold green]Budget set for Category {category_id}: ${budget.amount:.2f}[/bold green]")
        except Exception as e:
            console.print(f"[bold red]Error setting budget: {e}[/bold red]")

    def view_budgets(self):
        console.print("[bold blue]Budgets[/bold blue]")
        # This requires a method to get all budgets, which we didn't explicitly implement in repo yet
        # Let's list categories and show their budget if it exists.
        
        categories = self.transaction_service.category_repo.get_all()
        
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("Category", style="cyan")
        table.add_column("Monthly Budget", justify="right")
        
        for cat in categories:
            budget = self.budget_service.get_budget(cat.id, "MONTHLY")
            budget_str = f"${budget.amount:.2f}" if budget else "-"
            table.add_row(cat.name, budget_str)
            
        console.print(table)

    def _print_categories(self, categories):
        table = Table(show_header=True, header_style="bold yellow")
        table.add_column("ID", style="dim", width=4)
        table.add_column("Name")
        table.add_column("Type")
        
        for c in categories:
            table.add_row(str(c.id), c.name, c.type)
            
        console.print(table)
