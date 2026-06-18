"""Tests the flat rate carrier option"""
from decimal import Decimal

from src.domain import Category, CustomerTier, DestinationZone, Order, Price
from src.strategies import FlatRateStrategy


def test_flat_rate_returns_same_price_for_any_order() -> None:
    """When order is allowed for flat rate, all orders are
    quoted at same price"""
    strategy = FlatRateStrategy(base_fee=Price(15.00))
    order1 = Order(
        weight=Decimal("1.0"),
        distance=100.0,
        tags=[],
        subtotal=Price(10.0),
        customer_tier=CustomerTier.STANDARD,
        destination_zone=DestinationZone.LOCAL,
    )
    order2 = Order(
        weight=Decimal("50.0"),
        distance=5000.0,
        tags=[Category.FRAGILE, Category.HAZARDOUS],
        subtotal=Price(100.0),
        customer_tier=CustomerTier.PLATINUM,
        destination_zone=DestinationZone.REMOTE,
    )

    quote1 = strategy.get_quote(order1)
    quote2 = strategy.get_quote(order2)

    assert quote1 is not None
    assert quote2 is not None
    assert quote1.final_fee.value == Decimal("15.00")
    assert quote2.final_fee.value == Decimal("15.00")
