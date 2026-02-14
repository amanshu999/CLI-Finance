import asyncio
import inspect
import logging
from collections import defaultdict
from typing import Any, Callable, Dict, List, Coroutine

from .events import Event

logger = logging.getLogger(__name__)

Listener = Callable[[Event], Any] | Callable[[Event], Coroutine[Any, Any, Any]]

class EventDispatcher:
    """
    Antigravity Event Dispatcher.
    Handles event registration and emission.
    Supports both sync and async listeners.
    """
    def __init__(self):
        self._listeners: Dict[str, List[Listener]] = defaultdict(list)

    def register(self, event_name: str, listener: Listener) -> None:
        """Register a listener for a specific event."""
        if not callable(listener):
            raise ValueError(f"Listener for {event_name} must be callable.")
        
        self._listeners[event_name].append(listener)
        logger.debug(f"Registered listener {listener.__name__} for event '{event_name}'")

    async def emit(self, event_name: str, **payload: Any) -> None:
        """
        Emit an event asynchronously.
        Executes all listeners for the event.
        """
        event = Event(name=event_name, payload=payload)
        logger.debug(f"Emitting event: {event}")

        listeners = self._listeners.get(event_name, [])
        if not listeners:
            return

        results = []
        for listener in listeners:
            try:
                if inspect.iscoroutinefunction(listener):
                    results.append(listener(event))
                else:
                    # Run sync function in thread executor if needed, or directly.
                    # For simplicity in this architecture, we run sync directly but could await in loop.
                    # To be truly async-friendly, we should maybe use run_in_executor for blocking sync code.
                    # But for now, let's just call it.
                    listener(event)
            except Exception as e:
                logger.error(f"Error in listener {listener.__name__} for event '{event_name}': {e}", exc_info=True)

        if results:
            await asyncio.gather(*results, return_exceptions=True)

    def emit_sync(self, event_name: str, **payload: Any) -> None:
        """
        Emit an event synchronously (blocking).
        Useful for non-async contexts.
        Note: This will not await async listeners properly and might warn.
        In a purely sync app, async listeners shouldn't be registered if this is used.
        """
        event = Event(name=event_name, payload=payload)
        logger.debug(f"Emitting sync event: {event}")

        listeners = self._listeners.get(event_name, [])
        for listener in listeners:
            try:
                if inspect.iscoroutinefunction(listener):
                    logger.warning(f"Async listener {listener.__name__} skipped in emit_sync for '{event_name}'")
                else:
                    listener(event)
            except Exception as e:
                logger.error(f"Error in listener {listener.__name__} for event '{event_name}': {e}", exc_info=True)
