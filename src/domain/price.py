"""Price object"""

from decimal import Decimal


class Percentage:
    """Percentage in between 0 and 1. O means 0% 1 means 100%"""

    value: Decimal

    def __init__(self, value: float | Decimal):
        decimal_value = Decimal(str(value))
        if decimal_value < 0 or decimal_value > 1:
            raise ValueError("Percentage must be between 0 and 1")
        self.value = decimal_value

    def __str__(self) -> str:
        return str(self.value)


class Price:
    """Price Object"""

    value: Decimal

    def __init__(self, value: float | Decimal):
        decimal_value = Decimal(str(value))
        self.value = decimal_value

    def __str__(self) -> str:
        """Human-readable price representation"""
        return f"${self.value:.2f}"

    def __get_percentage_amount(self, percentage: Percentage) -> Price:
        raw_amount = self.value * percentage.value
        return Price(raw_amount.quantize(Decimal("1.00")))

    def add(self, price: Price):
        """Returns new price by adding the passed price"""
        return Price(self.value + price.value)

    def subtract(self, price: Price):
        """Returns new price by adding the passed price"""
        return Price(self.value - price.value)

    def get_discount_and_price_with_discount(
        self, discount_percent: Percentage
    ) -> tuple[Price, Price]:
        """Returns discount amount and price after discount is applied
        (discount, amount_after_applying_discount)
        """
        discount = self.__get_percentage_amount(percentage=discount_percent)
        after_discount = self.subtract(discount)
        return (discount, after_discount)

    def get_surcharge_and_price_with_surcharge(
        self, add_percentage: Percentage
    ) -> tuple[Price, Price]:
        """Returns the surcharge amount and the price after adding surcharge"""
        surcharge = self.__get_percentage_amount(percentage=add_percentage)
        after_surcharge = self.add(surcharge)
        return (surcharge, after_surcharge)
