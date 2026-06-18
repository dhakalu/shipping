"""Module that exposes functionality to generate
quote for express carrier option"""

from src.domain import (
    Category,
    Order,
    PriceAdjustment,
    PriceAdjustmentType,
    DestinationZone,
    Quote,
    Price,
    Percentage,
)


class ExpressCarrierStrategy:
    """generates quotes for express shipping options"""

    def __init__(
        self,
        base_fee: Price,
        fragile_sub_charge: Price,
        remote_multiplier: Percentage,
        supports_hazardous: bool,
    ):
        self.__base_fee = base_fee
        self.__fragile_sub_charge = fragile_sub_charge
        self.__remote_multiplier = remote_multiplier
        self.__supports_hazardous = supports_hazardous

    def get_quote(self, order: Order) -> Quote | None:
        """Returns express quote"""
        if self.__supports_hazardous is False and Category.HAZARDOUS in order.tags:
            return None
        sub_charge = (
            self.__fragile_sub_charge if Category.FRAGILE in order.tags else Price(0.00)
        )
        subtotal_before_adjustments = self.__base_fee.add(sub_charge)
        (adjustment, total) = (
            subtotal_before_adjustments.get_surcharge_and_price_with_surcharge(
                self.__remote_multiplier
            )
            if order.destination_zone is DestinationZone.REMOTE
            else (Price(0), subtotal_before_adjustments)
        )
        adjustments = (
            [
                PriceAdjustment(
                    type=PriceAdjustmentType.REMOTE_MULTIPLIER,
                    label=PriceAdjustmentType.REMOTE_MULTIPLIER.value[1],
                    factor=self.__remote_multiplier.value,
                    amount=adjustment.value,
                )
            ]
            if adjustment.value > 0
            else []
        )
        return Quote(
            chosen_method="express_carrier",
            base_fee=self.__base_fee,
            sub_charges=sub_charge,
            discounts=Price(0.0),
            subtotal_before_adjustments=subtotal_before_adjustments,
            pricing_adjustments=adjustments,
            final_fee=total,
            eta="Unknown",
        )
