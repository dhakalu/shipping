"""Tests for Price and Percentage domain objects."""
from decimal import Decimal

import pytest

from src.domain import Percentage, Price


def test_price_addition() -> None:
    """Returns the expected total when adding two Price objects."""
    price = Price(10)

    assert price.add(Price(2.5)).value == Decimal("12.5")


def test_price_subtraction() -> None:
    """Returns the expected total when subtracting one Price from another."""
    price = Price(10)

    assert price.subtract(Price(3)).value == Decimal("7")


def test_price_discount_calculation() -> None:
    """Computes discount amount and discounted total for a given percentage."""
    price = Price(100)
    percentage = Percentage(0.15)

    discount, after_discount = price.get_discount_and_price_with_discount(percentage)

    assert discount.value == Decimal("15.00")
    assert after_discount.value == Decimal("85.00")


def test_price_surcharge_calculation() -> None:
    """Computes surcharge amount and surcharged total for a given percentage."""
    price = Price(100)
    percentage = Percentage(0.15)

    surcharge, after_surcharge = price.get_surcharge_and_price_with_surcharge(percentage)

    assert surcharge.value == Decimal("15.00")
    assert after_surcharge.value == Decimal("115.00")


@pytest.mark.parametrize("invalid", [-0.1, 1.1])
def test_percentage_rejects_out_of_range_values(invalid: float) -> None:
    """Raises ValueError when percentage is outside the inclusive 0..1 range."""
    with pytest.raises(ValueError, match="between 0 and 1"):
        Percentage(invalid)