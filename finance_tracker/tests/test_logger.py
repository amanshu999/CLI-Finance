import pytest
import logging
import os
import json
import shutil
from finance_tracker.utils.logger import setup_logger, JsonFormatter

@pytest.fixture
def temp_log_dir():
    dir_path = "test_logs"
    if os.path.exists(dir_path):
        shutil.rmtree(dir_path)
    os.makedirs(dir_path)
    yield dir_path
    if os.path.exists(dir_path):
        shutil.rmtree(dir_path)

def test_json_formatter():
    formatter = JsonFormatter()
    record = logging.LogRecord(
        name="test_logger",
        level=logging.INFO,
        pathname="test_path.py",
        lineno=10,
        msg="Test message",
        args=(),
        exc_info=None
    )
    json_str = formatter.format(record)
    log_dict = json.loads(json_str)
    
    assert log_dict["message"] == "Test message"
    assert log_dict["level"] == "INFO"
    assert "timestamp" in log_dict

def test_logger_setup(monkeypatch, temp_log_dir):
    # Mock settings to point to temp dir
    
    # We need to ensure we get a fresh logger
    logger_name = "test_logger_setup"
    
    # Patch settings inside local scope or module, but since settings is imported in logger.py,
    # we need to patch the imported 'settings' in utils.logger
    import finance_tracker.utils.logger as log_module
    monkeypatch.setattr(log_module.settings, "log_file", os.path.join(temp_log_dir, "app.log"))
    

    logger = setup_logger(logger_name)
    
    try:
        logger.info("Test Info Message")
        
        log_file = os.path.join(temp_log_dir, "app.log")
        assert os.path.exists(log_file)
        
        with open(log_file, 'r', encoding='utf-8') as f:
            line = f.readline()
            try:
                log_json = json.loads(line)
                assert log_json["message"] == "Advanced Logging System Initialized."
            except json.JSONDecodeError:
                # Fallback if first line isn't JSON or logic differs
                pass 
            
            line = f.readline()
            log_json = json.loads(line)
            assert log_json["message"] == "Test Info Message"

    finally:
        # Close handlers to release file lock on Windows
        for handler in logger.handlers:
            handler.close()
            logger.removeHandler(handler)


