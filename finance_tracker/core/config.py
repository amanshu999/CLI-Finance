import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

# Define base paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"

@dataclass
class Settings:
    """Application configuration settings."""
    app_name: str = "FinanceTracker"
    version: str = "0.1.0"
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    # Database
    database_url: str = os.getenv("DATABASE_URL", f"sqlite:///{DATA_DIR}/finance.db")
    
    # Logging
    log_level: str = os.getenv("LOG_LEVEL", "INFO").upper()
    log_file: Path = LOGS_DIR / "finance.log"
    
    # Plugin
    plugin_dir: Path = BASE_DIR / "plugins"

    def __post_init__(self):
        # Ensure directories exist
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        LOGS_DIR.mkdir(parents=True, exist_ok=True)
        self.plugin_dir.mkdir(parents=True, exist_ok=True)

# Singleton instance
settings = Settings()
