"""Showcase strategy pattern"""

from src.strategies import ShippingStrategy
from src.domain import Order, Quote


class QuoteService:
    """Provides functionality of creating a quote for order"""

    def __init__(self, strategy: ShippingStrategy):
        self.strategy = strategy

    def get_quote(self, order: Order) -> Quote | None:
        """For given order, provides a quote. If the order
        is not deliverable return None"""
        return self.strategy.get_quote(order)

    def print_quote(self, quote: Quote) -> None:
        """Given a quote prints it"""
        print(f"print quote {quote}")
