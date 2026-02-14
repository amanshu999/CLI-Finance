import pytest
import os
import json
import csv
import shutil
from finance_tracker.core.models import Transaction
from finance_tracker.utils.exporter import export_transactions_csv, export_transactions_json

@pytest.fixture
def temp_export_dir():
    dir_path = "test_exports_utils"
    if os.path.exists(dir_path):
        shutil.rmtree(dir_path)
    os.makedirs(dir_path)
    yield dir_path
    if os.path.exists(dir_path):
        shutil.rmtree(dir_path)

def test_export_csv(temp_export_dir):
    transactions = [
        Transaction(1, "2023-01-01", 100.0, 1, "Test 1", "2023-01-01"),
        Transaction(2, "2023-01-02", 200.0, 2, "Test 2", "2023-01-02")
    ]
    filename = os.path.join(temp_export_dir, "transactions.csv")
    
    export_transactions_csv(transactions, filename)
    
    assert os.path.exists(filename)
    
    with open(filename, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        rows = list(reader)
        assert len(rows) == 3 # Header + 2 rows
        assert rows[0] == ['id', 'date', 'amount', 'category_id', 'description', 'created_at']
        assert rows[1][0] == '1'
        assert rows[1][2] == '100.0'

def test_export_json(temp_export_dir):
    transactions = [
        Transaction(1, "2023-01-01", 100.0, 1, "Test 1", "2023-01-01"),
    ]
    filename = os.path.join(temp_export_dir, "transactions.json")
    
    export_transactions_json(transactions, filename)
    
    assert os.path.exists(filename)
    
    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)
        assert len(data) == 1
        assert data[0]['id'] == 1
        assert data[0]['amount'] == 100.0
