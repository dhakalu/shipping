"""Price Adjustment domain object defination"""

from dataclasses import dataclass
from decimal import Decimal
from src.domain.price_adjustment_type import PriceAdjustmentType


@dataclass
class PriceAdjustment:
    """Price Adjust domain object"""

    type: PriceAdjustmentType
    label: str
    factor: Decimal
    amount: Decimal
