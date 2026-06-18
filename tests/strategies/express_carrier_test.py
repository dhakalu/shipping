"""Tests express carrier strategy"""
from decimal import Decimal

from src.domain import Category, CustomerTier, DestinationZone, Order, Percentage, Price
from src.strategies import ExpressCarrierStrategy


def test_express_carrier_basic() -> None:
    """When order qualifies for the express carrier 
    it returns the quote correctly"""
    strategy = ExpressCarrierStrategy(
        base_fee=Price(10.00),
        fragile_sub_charge=Price(4.00),
        remote_multiplier=Percentage(0.35),
        supports_hazardous=True,
    )
    order = Order(
        weight=Decimal("1.0"),
        distance=100.0,
        tags=[],
        subtotal=Price(10.0),
        customer_tier=CustomerTier.STANDARD,
        destination_zone=DestinationZone.LOCAL,
    )

    quote = strategy.get_quote(order)

    assert quote is not None
    assert quote.final_fee.value == Decimal("10.00")


def test_express_carrier_fragile_surcharge() -> None:
    """when the order is fragile adds the fragile surcharge
    correctly"""
    strategy = ExpressCarrierStrategy(
        base_fee=Price(10.00),
        fragile_sub_charge=Price(4.00),
        remote_multiplier=Percentage(0.35),
        supports_hazardous=True,
    )
    order = Order(
        weight=Decimal("1.0"),
        distance=100.0,
        tags=[Category.FRAGILE],
        subtotal=Price(10.0),
        customer_tier=CustomerTier.STANDARD,
        destination_zone=DestinationZone.LOCAL,
    )

    quote = strategy.get_quote(order)

    assert quote is not None
    assert quote.sub_charges.value == Decimal("4.00")
    assert quote.final_fee.value == Decimal("14.00")


def test_express_carrier_remote_multiplier() -> None:
    """When the order is to be delivered to remote location 
    it adds the remote multiplier correctly"""
    strategy = ExpressCarrierStrategy(
        base_fee=Price(10.00),
        fragile_sub_charge=Price(0.00),
        remote_multiplier=Percentage(0.35),
        supports_hazardous=True,
    )
    order = Order(
        weight=Decimal("1.0"),
        distance=100.0,
        tags=[],
        subtotal=Price(10.0),
        customer_tier=CustomerTier.STANDARD,
        destination_zone=DestinationZone.REMOTE,
    )

    quote = strategy.get_quote(order)

    assert quote is not None
    assert quote.final_fee.value == Decimal("13.50")
    assert len(quote.pricing_adjustments) == 1
    assert quote.pricing_adjustments[0].amount == Decimal("3.50")


def test_express_carrier_hazmat_rejected() -> None:
    """When hazard materials are in order and policy restricts
    the hazard materials, the quote is None."""
    strategy = ExpressCarrierStrategy(
        base_fee=Price(10.00),
        fragile_sub_charge=Price(4.00),
        remote_multiplier=Percentage(0.35),
        supports_hazardous=False,
    )
    order = Order(
        weight=Decimal("1.0"),
        distance=100.0,
        tags=[Category.HAZARDOUS],
        subtotal=Price(10.0),
        customer_tier=CustomerTier.STANDARD,
        destination_zone=DestinationZone.LOCAL,
    )

    assert strategy.get_quote(order) is None
