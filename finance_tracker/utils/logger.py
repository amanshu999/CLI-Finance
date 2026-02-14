import logging
import logging.handlers
import json
import os
from datetime import datetime
from finance_tracker.core.config import settings

class JsonFormatter(logging.Formatter):
    """
    Formatter that outputs JSON strings after parsing the LogRecord.
    """
    def format(self, record):
        log_record = {
            "timestamp": datetime.fromtimestamp(record.created).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "module": record.module,
            "line": record.lineno
        }
        
        if record.exc_info:
            log_record["exception"] = self.formatException(record.exc_info)
            
        return json.dumps(log_record)

def setup_logger(name: str = "finance_tracker") -> logging.Logger:
    """
    Sets up the advanced logger with rotation and structured logging.
    """
    logger = logging.getLogger(name)
    logger.setLevel(settings.log_level)

    # Prevent duplicate handlers
    if logger.handlers:
        return logger

    # Ensure log directory exists
    log_dir = os.path.dirname(settings.log_file)
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    # --- File Handler (JSON, Rotating) ---
    # Max size 5MB, keep 5 backups
    file_handler = logging.handlers.RotatingFileHandler(
        settings.log_file, 
        maxBytes=5*1024*1024, 
        backupCount=5, 
        encoding="utf-8"
    )
    file_handler.setFormatter(JsonFormatter())
    file_handler.setLevel(settings.log_level)
    logger.addHandler(file_handler)

    # --- Console Handler (Human Readable) ---
    console_handler = logging.StreamHandler()
    console_formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    console_handler.setFormatter(console_formatter)
    console_handler.setLevel(settings.log_level)
    logger.addHandler(console_handler)

    logger.info("Advanced Logging System Initialized.")
    return logger
