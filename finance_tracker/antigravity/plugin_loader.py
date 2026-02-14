import importlib.util
import os
import sys
import logging
from typing import List
from finance_tracker.antigravity.dispatcher import EventDispatcher

logger = logging.getLogger(__name__)

class PluginLoader:
    def __init__(self, plugin_dir: str):
        self.plugin_dir = plugin_dir

    def load_plugins(self, dispatcher: EventDispatcher) -> List[str]:
        """
        Loads all plugins from the plugin directory.
        Plugins must have a 'register_plugin(dispatcher)' function.
        """
        loaded_plugins = []
        
        if not os.path.exists(self.plugin_dir):
            logger.warning(f"Plugin directory {self.plugin_dir} does not exist.")
            return []
            
        sys.path.append(self.plugin_dir)

        for filename in os.listdir(self.plugin_dir):
            if filename.endswith(".py") and not filename.startswith("__"):
                module_name = filename[:-3]
                file_path = os.path.join(self.plugin_dir, filename)
                
                try:
                    spec = importlib.util.spec_from_file_location(module_name, file_path)
                    if spec and spec.loader:
                        module = importlib.util.module_from_spec(spec)
                        sys.modules[module_name] = module
                        spec.loader.exec_module(module)
                        
                        if hasattr(module, "register_plugin"):
                            module.register_plugin(dispatcher)
                            loaded_plugins.append(module_name)
                            logger.info(f"Loaded plugin: {module_name}")
                        else:
                            logger.debug(f"Skipping {module_name}: No register_plugin function.")
                except Exception as e:
                    logger.error(f"Failed to load plugin {module_name}: {e}")

        return loaded_plugins
