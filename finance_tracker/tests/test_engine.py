import pytest
import shutil
import os
from unittest.mock import Mock, patch
from finance_tracker.antigravity.engine import AntigravityEngine
from finance_tracker.antigravity.container import Container
from finance_tracker.core.config import settings

@pytest.fixture
def mock_plugin_dir():
    dir_path = "test_engine_plugins"
    os.makedirs(dir_path, exist_ok=True)
    yield dir_path
    if os.path.exists(dir_path):
        shutil.rmtree(dir_path)

def test_container_registration():
    # Test Singleton
    Container.set("test_service", "foo")
    assert Container.get("test_service") == "foo"
    assert Container.get("non_existent") is None

    # Test Interface/Implementation
    class IService: pass
    class ServiceImpl(IService): pass
    
    Container.register(IService, ServiceImpl)
    assert Container.resolve(IService) == ServiceImpl
    assert Container.resolve(str) is None

def test_engine_initialization(monkeypatch, mock_plugin_dir):
    # Patch settings to use mock plugin dir
    monkeypatch.setattr(settings, "plugin_dir", mock_plugin_dir)
    
    engine = AntigravityEngine()
    
    assert Container.get("dispatcher") == engine.dispatcher
    assert Container.get("engine") == engine

def test_engine_start(monkeypatch, mock_plugin_dir):
    monkeypatch.setattr(settings, "plugin_dir", mock_plugin_dir)
    engine = AntigravityEngine()
    
    # Mock dispatcher to verify emission
    engine.dispatcher = Mock()
    # Mock plugin loader to verify loading
    engine.plugin_loader = Mock()
    
    engine.start()
    
    engine.plugin_loader.load_plugins.assert_called_with(engine.dispatcher)
    engine.dispatcher.emit_sync.assert_called_with("engine.started")
