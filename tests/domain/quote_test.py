"""Tests for Quote rendering and pricing field visibility."""

from decimal import Decimal

from src.domain import Price, PriceAdjustment, PriceAdjustmentType, Quote


def test_quote_str_includes_key_pricing_fields() -> None:
    """Includes key quote fields and adjustments in the string representation."""
    quote = Quote(
        chosen_method="express_carrier",
        base_fee=Price(10),
        sub_charges=Price(4),
        discounts=Price(0),
        subtotal_before_adjustments=Price(14),
        pricing_adjustments=[
            PriceAdjustment(
                type=PriceAdjustmentType.REMOTE_MULTIPLIER,
                label="Remote area adjustment",
                factor=Decimal("0.35"),
                amount=Decimal("4.90"),
            )
        ],
        final_fee=Price(18.9),
        eta="Unknown",
    )

    rendered = str(quote)

    assert "express_carrier" in rendered
    assert "Base Fee" in rendered
    assert "Final Fee" in rendered
    assert "Remote area adjustment" in rendered