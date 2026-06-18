"""Tests for the base ShippingStrategy protocol contract."""

from decimal import Decimal

from src.domain import Category, CustomerTier, DestinationZone, Order, Percentage, Price
from src.strategies import (
    EcoCarrierStrategy,
    ExpressCarrierStrategy,
    FlatRateStrategy,
    ShippingStrategy,
    WeightBasedStrategy,
)


def test_strategies_satisfy_shipping_strategy_protocol() -> None:
    """Verifies all concrete strategy implementations satisfy ShippingStrategy."""
    strategies: list[ShippingStrategy] = [
        ExpressCarrierStrategy(
            base_fee=Price(10.00),
            fragile_sub_charge=Price(4.00),
            remote_multiplier=Percentage(0.35),
            supports_hazardous=True,
        ),
        EcoCarrierStrategy(
            base_fee=Price(10.00),
            green_discount_percent=Percentage(0.10),
            max_distance_km=1000.0,
        ),
        FlatRateStrategy(base_fee=Price(15.00)),
        WeightBasedStrategy(
            base_fee=Price(5.00),
            fee_per_kg=Price(2.00),
            heavy_cap_kg=50.0,
            reject_overweight=True,
        ),
    ]

    assert all(isinstance(strategy, ShippingStrategy) for strategy in strategies)


def test_protocol_accepts_order_with_expected_shape() -> None:
    """Confirms an Order instance exposes the fields expected by strategies."""
    order = Order(
        weight=Decimal("1.0"),
        distance=10.0,
        tags=[Category.FRAGILE],
        subtotal=Price(10.0),
        customer_tier=CustomerTier.STANDARD,
        destination_zone=DestinationZone.LOCAL,
    )

    assert order.distance == 10.0