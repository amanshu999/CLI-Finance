import csv
import json
import os
from typing import List
from dataclasses import asdict
from finance_tracker.core.models import Transaction

def export_transactions_csv(transactions: List[Transaction], filename: str):
    """
    Exports a list of transactions to a CSV file.
    """
    if not transactions:
        # Create empty file with headers
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['id', 'date', 'amount', 'category_id', 'description', 'created_at'])
        return

    # Ensure directory exists
    os.makedirs(os.path.dirname(os.path.abspath(filename)), exist_ok=True)

    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        # Write Header
        # We assume all transactions have same structure, take fields from the first one
        # or manually specify for stability.
        headers = ['id', 'date', 'amount', 'category_id', 'description', 'created_at']
        writer.writerow(headers)
        
        for t in transactions:
            writer.writerow([
                t.id, 
                t.date, 
                t.amount, 
                t.category_id, 
                t.description, 
                t.created_at
            ])

def export_transactions_json(transactions: List[Transaction], filename: str):
    """
    Exports a list of transactions to a JSON file.
    """
    # Ensure directory exists
    os.makedirs(os.path.dirname(os.path.abspath(filename)), exist_ok=True)
    
    data = [asdict(t) for t in transactions]
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, default=str)
