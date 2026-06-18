"""Sanity check for order object"""
from decimal import Decimal

from src.domain import Category, CustomerTier, DestinationZone, Order, Price


def test_order_holds_domain_fields() -> None:
    """make sure all the fields are correctly 
    stored"""
    order = Order(
        weight=Decimal("2.5"),
        distance=120.0,
        tags=[Category.FRAGILE],
        subtotal=Price(19.99),
        customer_tier=CustomerTier.GOLD,
        destination_zone=DestinationZone.REGIONAL,
    )

    assert order.weight == Decimal("2.5")
    assert order.distance == 120.0
    assert order.tags == [Category.FRAGILE]
    assert order.subtotal.value == Decimal("19.99")
    assert order.customer_tier is CustomerTier.GOLD
    assert order.destination_zone is DestinationZone.REGIONAL