"""Tests the carrier option to charge per weight"""
from decimal import Decimal

from src.domain import CustomerTier, DestinationZone, Order, Price
from src.strategies import WeightBasedStrategy


def test_weight_based_calculates_fee_per_kg() -> None:
    """Charges are applied correct per kg"""
    strategy = WeightBasedStrategy(
        base_fee=Price(5.00),
        fee_per_kg=Price(2.00),
        heavy_cap_kg=100.0,
        reject_overweight=True,
    )
    order = Order(
        weight=Decimal("10.0"),
        distance=100.0,
        tags=[],
        subtotal=Price(50.0),
        customer_tier=CustomerTier.STANDARD,
        destination_zone=DestinationZone.LOCAL,
    )

    quote = strategy.get_quote(order)

    assert quote is not None
    assert quote.final_fee.value == Decimal("25.00")
    assert quote.sub_charges.value == Decimal("20.00")


def test_weight_based_rejects_heavy_order_when_configured() -> None:
    """Order which is heavier than maximum allowed weight is 
    rejected"""
    strategy = WeightBasedStrategy(
        base_fee=Price(5.00),
        fee_per_kg=Price(2.00),
        heavy_cap_kg=50.0,
        reject_overweight=True,
    )
    order = Order(
        weight=Decimal("100.0"),
        distance=100.0,
        tags=[],
        subtotal=Price(100.0),
        customer_tier=CustomerTier.STANDARD,
        destination_zone=DestinationZone.LOCAL,
    )

    assert strategy.get_quote(order) is None
