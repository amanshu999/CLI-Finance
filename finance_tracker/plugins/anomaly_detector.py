import logging
from finance_tracker.antigravity.events import Event
from finance_tracker.antigravity.dispatcher import EventDispatcher

logger = logging.getLogger(__name__)

def on_transaction_created(event: Event):
    """
    Listener for transaction.created event.
    Detects anomalies (simplified high value check for demo).
    """
    transaction = event.payload.get("transaction")
    if not transaction:
        return

    # Simple logic: If transaction amount > 1000, flag it.
    # IN REAL WORLD: We would query historical stats here.
    if transaction.amount > 1000.0:
        logger.warning(f"[ANOMALY DETECTED] High value transaction: {transaction.amount} ({transaction.description})")
        print(f"\n[!] ANOMALY DETECTED: High value transaction ${transaction.amount} for '{transaction.description}'")

def register_plugin(dispatcher: EventDispatcher):
    """Entry point for the plugin loader."""
    dispatcher.register("transaction.created", on_transaction_created)
    logger.info("Anomaly Detector plugin registered.")
