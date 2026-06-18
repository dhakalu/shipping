"""Tests for price adjustment enum"""
from decimal import Decimal

from src.domain import PriceAdjustment, PriceAdjustmentType


def test_price_adjustment_dataclass_fields() -> None:
    """make sure all the fields are registered correctly"""
    adjustment = PriceAdjustment(
        type=PriceAdjustmentType.REMOTE_MULTIPLIER,
        label="Remote area adjustment",
        factor=Decimal("0.35"),
        amount=Decimal("3.50"),
    )

    assert adjustment.type is PriceAdjustmentType.REMOTE_MULTIPLIER
    assert adjustment.label == "Remote area adjustment"
    assert adjustment.factor == Decimal("0.35")
    assert adjustment.amount == Decimal("3.50")