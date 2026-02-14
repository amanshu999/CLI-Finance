import sys
from pathlib import Path

# Add project root to python path
sys.path.append(str(Path(__file__).parent))

from finance_tracker.core.config import settings
from finance_tracker.core.database import db
from finance_tracker.core.logger import logger

def init_db():
    schema_path = Path(__file__).parent / "finance_tracker" / "core" / "schema.sql"
    if not schema_path.exists():
        logger.error(f"Schema not found at {schema_path}")
        return

    try:
        db.init_db(schema_path)
        print("Database initialized successfully.")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        print(f"Error: {e}")

def main():
    if len(sys.argv) > 1:
        if sys.argv[1] == "init-db":
            init_db()
        elif sys.argv[1] == "run":
            from finance_tracker.cli.menu import run_menu
            run_menu()
        elif sys.argv[1] == "seed":
            from finance_tracker.sample_data import generate_sample_data
            generate_sample_data()
        else:
            print("Usage: python manage.py [init-db|run|seed]")
    else:
        print("Usage: python manage.py [init-db|run|seed]")
        print(f"Config: {settings}")

if __name__ == "__main__":
    main()
