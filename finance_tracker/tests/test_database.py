import pytest
import sqlite3
import os
from pathlib import Path
from finance_tracker.core.database import DatabaseManager

@pytest.fixture
def temp_db_path(tmp_path):
    db_file = tmp_path / "test_db.sqlite"
    return str(db_file)

def test_database_connection(temp_db_path):
    db_manager = DatabaseManager(temp_db_path)
    
    with db_manager.get_connection() as conn:
        assert isinstance(conn, sqlite3.Connection)
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE test (id INTEGER PRIMARY KEY, name TEXT)")
        cursor.execute("INSERT INTO test (name) VALUES ('test')")
    
    # Verify persistence check (requires new connection)
    with db_manager.get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM test WHERE id=1")
        row = cursor.fetchone()
        assert row[0] == 'test'

def test_database_rollback_on_error(temp_db_path):
    db_manager = DatabaseManager(temp_db_path)
    
    # Create table first
    with db_manager.get_connection() as conn:
        conn.execute("CREATE TABLE test (id INTEGER PRIMARY KEY, val INTEGER)")
        conn.execute("INSERT INTO test (val) VALUES (1)")
    
    # Try transaction that fails
    with pytest.raises(ValueError):
        with db_manager.get_connection() as conn:
            conn.execute("INSERT INTO test (val) VALUES (2)")
            raise ValueError("Force Rollback")
    
    # Verify second insert was rolled back
    with db_manager.get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM test")
        count = cursor.fetchone()[0]
        assert count == 1

def test_execute_script(temp_db_path):
    db_manager = DatabaseManager(temp_db_path)
    script_content = """
    CREATE TABLE foo (id INT);
    INSERT INTO foo VALUES (1);
    INSERT INTO foo VALUES (2);
    """
    # Create a temporary script file
    script_path = Path(os.path.join(os.path.dirname(temp_db_path), "test_script.sql"))
    with open(script_path, "w") as f:
        f.write(script_content)
        
    db_manager.execute_script(script_path)
    
    with db_manager.get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM foo")
        assert cursor.fetchone()[0] == 2
        
    os.remove(script_path)

def test_execute_script_not_found(temp_db_path):
    db_manager = DatabaseManager(temp_db_path)
    with pytest.raises(FileNotFoundError):
        db_manager.execute_script(Path("non_existent.sql"))
