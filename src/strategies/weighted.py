"""Creates shipping quote for weight based shipping options"""
from src.domain import Price, Order, Quote


class WeightBasedStrategy:
    """Create quote for weight based shipping"""

    def __init__(
        self,
        base_fee: Price,
        fee_per_kg: Price,
        heavy_cap_kg: float,
        reject_overweight: bool,
    ):
        self.__base_fee = base_fee
        self.__fee_per_kg = fee_per_kg
        self.__heavy_cap_kg = heavy_cap_kg
        self.__reject_overweight = reject_overweight

    def get_quote(self, order: Order) -> Quote | None:
        """Returns weight based quote"""
        if order.weight > self.__heavy_cap_kg and self.__reject_overweight:
            return None
        weight_fee = Price(order.weight * self.__fee_per_kg.value)
        total_fee = self.__base_fee.add(weight_fee)
        return Quote(
            chosen_method="weight_based",
            base_fee=self.__base_fee,
            sub_charges=weight_fee,
            discounts=Price(0.0),
            subtotal_before_adjustments=total_fee,
            pricing_adjustments=[],
            final_fee=total_fee,
            eta="Unknown",
        )
