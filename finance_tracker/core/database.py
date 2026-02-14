import sqlite3
import contextlib
from pathlib import Path
from typing import Generator, Any, List, Optional
from .config import settings
from .logger import logger

class DatabaseManager:
    """
    Manages SQLite database connections and execution using Context Managers.
    Follows the Repository pattern's infrastructure layer needs.
    """
    def __init__(self, db_url: str = settings.database_url):
        self.db_path = db_url.replace("sqlite:///", "")
        self._connection: Optional[sqlite3.Connection] = None

    @contextlib.contextmanager
    def get_connection(self) -> Generator[sqlite3.Connection, None, None]:
        """Provide a transactional scope around a series of operations."""
        conn = sqlite3.connect(
            self.db_path, 
            detect_types=sqlite3.PARSE_DECLTYPES | sqlite3.PARSE_COLNAMES
        )
        # Enable WAL mode for better concurrency and performance
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        
        conn.row_factory = sqlite3.Row  # Return dict-like rows
        try:
            yield conn
            conn.commit()
        except Exception as e:
            conn.rollback()
            logger.error(f"Database transaction failed: {e}")
            raise
        finally:
            conn.close()

    def execute_script(self, script_path: Path) -> None:
        """Execute a SQL script file."""
        if not script_path.exists():
            logger.error(f"Schema file not found: {script_path}")
            raise FileNotFoundError(f"Schema file not found: {script_path}")
            
        with self.get_connection() as conn:
            with open(script_path, "r", encoding="utf-8") as f:
                conn.executescript(f.read())
            logger.info(f"Executed script: {script_path}")

    def init_db(self, schema_path: Path) -> None:
        """Initialize the database with schema."""
        logger.info("Initializing database...")
        self.execute_script(schema_path)
        logger.info("Database initialized successfully.")

# Initialize global DB manager
db = DatabaseManager()
