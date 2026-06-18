"""Base strategy for all the strategy"""

from typing import Protocol, runtime_checkable
from src.domain import Order, Quote


@runtime_checkable
class ShippingStrategy(Protocol):
    """base strategy for all the strategies to follow"""

    def get_quote(self, order: Order) -> Quote | None:
        """Returns quote for a given order"""
