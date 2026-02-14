from typing import Any, Dict, Type

class Container:
    """
    Simple Dependency Injection Container.
    Stores and provides access to services and singletons.
    """
    _services: Dict[Type, Any] = {}
    _instances: Dict[str, Any] = {}

    @classmethod
    def register(cls, interface: Type, implementation: Any) -> None:
        cls._services[interface] = implementation
    
    @classmethod
    def resolve(cls, interface: Type) -> Any:
        return cls._services.get(interface)

    @classmethod
    def set(cls, key: str, instance: Any) -> None:
        cls._instances[key] = instance

    @classmethod
    def get(cls, key: str) -> Any:
        return cls._instances.get(key)
