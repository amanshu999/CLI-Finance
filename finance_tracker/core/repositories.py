from typing import List, Optional
from finance_tracker.core.database import db
from finance_tracker.core.models import Category, Transaction, Budget

# --- Repositories ---

class BaseRepository:
    """Base repository with common database access."""
    def __init__(self):
        self.db = db

class CategoryRepository(BaseRepository):
    def get_all(self) -> List[Category]:
        with self.db.get_connection() as conn:
            cursor = conn.execute("SELECT * FROM categories ORDER BY name")
            return [Category(**dict(row)) for row in cursor.fetchall()]

    def get_by_name(self, name: str) -> Optional[Category]:
        with self.db.get_connection() as conn:
            cursor = conn.execute("SELECT * FROM categories WHERE name = ?", (name,))
            row = cursor.fetchone()
            return Category(**dict(row)) if row else None
            
    def get_by_id(self, id: int) -> Optional[Category]:
        with self.db.get_connection() as conn:
            cursor = conn.execute("SELECT * FROM categories WHERE id = ?", (id,))
            row = cursor.fetchone()
            return Category(**dict(row)) if row else None

    def create(self, name: str, type: str) -> Category:
        with self.db.get_connection() as conn:
            cursor = conn.execute(
                "INSERT INTO categories (name, type) VALUES (?, ?)", 
                (name, type)
            )
            category_id = cursor.lastrowid
            
        return self.get_by_id(category_id) # type: ignore

class TransactionRepository(BaseRepository):
    def add(self, date: str, amount: float, category_id: int, description: str = "") -> Transaction:
        with self.db.get_connection() as conn:
            cursor = conn.execute(
                """
                INSERT INTO transactions (date, amount, category_id, description) 
                VALUES (?, ?, ?, ?)
                """,
                (date, amount, category_id, description)
            )
            transaction_id = cursor.lastrowid
            
        return self.get_by_id(transaction_id) # type: ignore
        
    def get_by_id(self, id: int) -> Optional[Transaction]:
        with self.db.get_connection() as conn:
            cursor = conn.execute("SELECT * FROM transactions WHERE id = ?", (id,))
            row = cursor.fetchone()
            return Transaction(**dict(row)) if row else None

    def get_all(self, limit: int = 100, offset: int = 0) -> List[Transaction]:
        with self.db.get_connection() as conn:
            cursor = conn.execute(
                "SELECT * FROM transactions ORDER BY date DESC LIMIT ? OFFSET ?",
                (limit, offset)
            )
            return [Transaction(**dict(row)) for row in cursor.fetchall()]

class BudgetRepository(BaseRepository):
    def set_budget(self, category_id: int, amount: float, period: str = 'MONTHLY') -> Budget:
        with self.db.get_connection() as conn:
            # Upsert using INSERT OR REPLACE
            cursor = conn.execute(
                """
                INSERT OR REPLACE INTO budgets (id, category_id, amount, period, created_at)
                VALUES (
                    (SELECT id FROM budgets WHERE category_id = ? AND period = ?),
                    ?, ?, ?, CURRENT_TIMESTAMP
                )
                """,
                (category_id, period, category_id, amount, period)
            )
            
        return self.get_by_category(category_id, period) # type: ignore

    def get_by_category(self, category_id: int, period: str = 'MONTHLY') -> Optional[Budget]:
        with self.db.get_connection() as conn:
            cursor = conn.execute(
                "SELECT * FROM budgets WHERE category_id = ? AND period = ?",
                (category_id, period)
            )
            row = cursor.fetchone()
            return Budget(**dict(row)) if row else None
