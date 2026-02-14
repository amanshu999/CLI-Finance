import pytest
import asyncio
from unittest.mock import Mock, AsyncMock
from finance_tracker.antigravity.dispatcher import EventDispatcher
from finance_tracker.antigravity.events import Event

@pytest.mark.asyncio
async def test_event_dispatcher_async_listener():
    dispatcher = EventDispatcher()
    mock_listener = AsyncMock()
    
    dispatcher.register("test.event", mock_listener)
    await dispatcher.emit("test.event", data="test_payload")
    
    mock_listener.assert_called_once()
    call_args = mock_listener.call_args[0][0]
    assert isinstance(call_args, Event)
    assert call_args.name == "test.event"
    assert call_args.payload == {"data": "test_payload"}

def test_event_dispatcher_sync_listener():
    dispatcher = EventDispatcher()
    mock_listener = Mock()
    mock_listener.__name__ = "mock_listener"
    
    dispatcher.register("test.sync", mock_listener)
    dispatcher.emit_sync("test.sync", data="test")
    
    mock_listener.assert_called_once()
    args, _ = mock_listener.call_args
    event = args[0]
    assert event.name == "test.sync"
    assert event.payload == {"data": "test"}

def test_multiple_listeners():
    dispatcher = EventDispatcher()
    l1 = Mock()
    l1.__name__ = "l1"
    l2 = Mock()
    l2.__name__ = "l2"
    
    dispatcher.register("multi.event", l1)
    dispatcher.register("multi.event", l2)
    
    dispatcher.emit_sync("multi.event")
    
    l1.assert_called_once()
    l2.assert_called_once()

@pytest.mark.asyncio
async def test_mixed_listeners():
    dispatcher = EventDispatcher()
    sync_l = Mock()
    sync_l.__name__ = "sync_l"
    async_l = AsyncMock()
    async_l.__name__ = "async_l"
    
    dispatcher.register("mixed.event", sync_l)
    dispatcher.register("mixed.event", async_l)
    
    await dispatcher.emit("mixed.event")
    
    sync_l.assert_called_once()
    async_l.assert_awaited_once()
