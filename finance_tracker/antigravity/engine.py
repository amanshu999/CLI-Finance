from typing import Optional
import logging
from .dispatcher import EventDispatcher
from .container import Container

logger = logging.getLogger(__name__)

from .plugin_loader import PluginLoader
from ..core.config import settings

class AntigravityEngine:
    """
    Core Engine for the Finance Tracker.
    Connects the Event System, Dependency Injection, and other components.
    """
    def __init__(self):
        self.dispatcher = EventDispatcher()
        self.plugin_loader = PluginLoader(str(settings.plugin_dir))
        self._initialize_container()

    def _initialize_container(self):
        """Register core services in the container."""
        Container.set("dispatcher", self.dispatcher)
        Container.set("engine", self)
        logger.info("Antigravity Engine initialized.")

    def start(self):
        """Start the engine (e.g., load plugins, start background tasks)."""
        logger.info("Starting Antigravity Engine...")
        self.plugin_loader.load_plugins(self.dispatcher)
        self.dispatcher.emit_sync("engine.started")

    def stop(self):
        """Stop the engine."""
        logger.info("Stopping Antigravity Engine...")
        self.dispatcher.emit_sync("engine.stopped")

# Global Engine Instance option (though usually instantiated in main)
# engine = AntigravityEngine()
