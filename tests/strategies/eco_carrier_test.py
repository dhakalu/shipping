"""Tests eco carrier strategy"""
from decimal import Decimal

from src.domain import CustomerTier, DestinationZone, Order, Percentage, Price
from src.strategies import EcoCarrierStrategy


def test_eco_carrier_basic() -> None:
    """When order qualifies for eco it returns quote
    correctly"""
    strategy = EcoCarrierStrategy(
        base_fee=Price(10.00),
        green_discount_percent=Percentage(0.10),
        max_distance_km=1000.0,
    )
    order = Order(
        weight=Decimal("1.0"),
        distance=500.0,
        tags=[],
        subtotal=Price(10.0),
        customer_tier=CustomerTier.STANDARD,
        destination_zone=DestinationZone.LOCAL,
    )

    quote = strategy.get_quote(order)

    assert quote is not None
    assert quote.final_fee.value == Decimal("9.00")
    assert quote.discounts.value == Decimal("1.00")


def test_eco_carrier_exceeds_distance() -> None:
    """when the distance is more than whats allowed for eco 
    carrier it does not return any quote"""
    strategy = EcoCarrierStrategy(
        base_fee=Price(10.00),
        green_discount_percent=Percentage(0.10),
        max_distance_km=500.0,
    )
    order = Order(
        weight=Decimal("1.0"),
        distance=1000.0,
        tags=[],
        subtotal=Price(10.0),
        customer_tier=CustomerTier.STANDARD,
        destination_zone=DestinationZone.LOCAL,
    )

    assert strategy.get_quote(order) is None
