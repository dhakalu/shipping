"""module that exposes functionality to create quote for flat rate
shippings"""

from src.domain import Quote, Order, Price


class FlatRateStrategy:
    """uses flat rate to ship to any location"""

    def __init__(self, base_fee: Price):
        self.__base_fee = base_fee

    def get_quote(self, order: Order) -> Quote | None:
        """Returns flat rate quote regardless of order"""
        return Quote(
            chosen_method="flat_rate",
            base_fee=self.__base_fee,
            sub_charges=Price(0.0),
            discounts=Price(0.0),
            pricing_adjustments=[],
            subtotal_before_adjustments=self.__base_fee,
            final_fee=self.__base_fee,
            eta="Unknown",
        )
