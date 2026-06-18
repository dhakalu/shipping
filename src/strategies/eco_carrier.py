"""module that exposes functionality to generate quote for eco
carrier option"""

from src.domain import Order, Quote, Price, Percentage


class EcoCarrierStrategy:
    """Generates quote for eco carrier option"""

    def __init__(
        self,
        base_fee: Price,
        green_discount_percent: Percentage,
        max_distance_km: float,
    ):
        self.__base_fee = base_fee
        self.__green_discount_percent = green_discount_percent
        self.__max_distance_km = max_distance_km

    def get_quote(self, order: Order) -> Quote | None:
        """Returns the quote for eco carrier option"""
        if order.distance > self.__max_distance_km:
            return None

        (discount, subtotal_before_adjustment) = (
            self.__base_fee.get_discount_and_price_with_discount(
                self.__green_discount_percent
            )
        )

        return Quote(
            chosen_method="eco_carrier",
            base_fee=self.__base_fee,
            sub_charges=Price(0.00),
            discounts=discount,
              subtotal_before_adjustments=self.__base_fee,
            pricing_adjustments=[],
            final_fee=subtotal_before_adjustment,
            eta="Unknown",
        )
