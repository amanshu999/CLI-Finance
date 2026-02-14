import pytest
from unittest.mock import Mock, call
import os
import sys
from finance_tracker.antigravity.plugin_loader import PluginLoader
from finance_tracker.antigravity.dispatcher import EventDispatcher

def test_plugin_loading():
    # Setup mock plugin directory
    plugin_code = """
def register_plugin(dispatcher):
    dispatcher.register("test.event", lambda e: print("Plugin Loaded"))
"""
    os.makedirs("test_plugins", exist_ok=True)
    with open("test_plugins/mock_plugin.py", "w") as f:
        f.write(plugin_code)
        
    dispatcher = Mock()
    loader = PluginLoader("test_plugins")
    
    loaded = loader.load_plugins(dispatcher)
    
    assert "mock_plugin" in loaded
    dispatcher.register.assert_called()
    
    # Cleanup
    try:
        os.remove("test_plugins/mock_plugin.py")
        os.rmdir("test_plugins")
    except:
        pass
