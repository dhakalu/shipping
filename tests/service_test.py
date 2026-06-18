"""Tests for QuoteService behavior and strategy delegation."""

from decimal import Decimal

from src.domain import Category, CustomerTier, DestinationZone, Order, Percentage, Price
from src.service import QuoteService
from src.strategies import ExpressCarrierStrategy


def test_quote_service_delegates_to_strategy() -> None:
    """Delegates quote generation to the configured strategy implementation."""
    service = QuoteService(
        ExpressCarrierStrategy(
            base_fee=Price(10.00),
            fragile_sub_charge=Price(4.00),
            remote_multiplier=Percentage(0.35),
            supports_hazardous=True,
        )
    )
    order = Order(
        weight=Decimal("1.0"),
        distance=100.0,
        tags=[Category.FRAGILE],
        subtotal=Price(10.0),
        customer_tier=CustomerTier.STANDARD,
        destination_zone=DestinationZone.LOCAL,
    )

    quote = service.get_quote(order)

    assert quote is not None
    assert quote.final_fee.value == Decimal("14.00")