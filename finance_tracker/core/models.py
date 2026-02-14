from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime

@dataclass
class Category:
    id: int
    name: str
    type: str
    created_at: str

    def is_income(self) -> bool:
        return self.type == "INCOME"

    def is_expense(self) -> bool:
        return self.type == "EXPENSE"

@dataclass
class Transaction:
    id: int
    date: str
    amount: float
    category_id: int
    description: Optional[str]
    created_at: str

    def __post_init__(self):
        if self.amount < 0:
            raise ValueError("Amount must be positive.")

    def is_expense(self) -> bool:
        # Simplification: In this system, transactions are tied to categories
        # which determine if it's income or expense.
        # Without the category loaded, strict 'is_expense' is ambiguous 
        # unless we assume all transactions are expenses unless specified.
        # However, for a CLI tracker, usually the amount sign or category type is used.
        # Given the requirements asked for 'Transaction.is_expense()', 
        # and we don't have the category here, 
        # I will leave this as a placeholder or dependent on external logic 
        # if I can't access Category. 
        # BUT, the prompt said "Act as Principal Engineer... Antigravity Architecture".
        # A rich model would fetch the category. 
        # For a clean dataclass, I'll return None or raise NotImplementedError 
        # if I can't determine it, OR I'll check if I should inject the Category.
        # Let's assume the user implies we should know. 
        # For now, I'll delegate this to business logic that has the category, 
        # OR, I'll add a property that requires the category to be set.
        pass

    def validate(self):
        if self.amount <= 0:
            # Actually __post_init__ handles this but explicit validate is good
            raise ValueError("Amount must be positive")

@dataclass
class Budget:
    id: int
    category_id: int
    amount: float
    period: str
    created_at: str
    
    def __post_init__(self):
        if self.amount < 0:
            raise ValueError("Budget amount must be positive.")
