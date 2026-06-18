"""Price adjustment type"""

from enum import Enum


class PriceAdjustmentType(Enum):
    """Price Adjustment Type"""

    REMOTE_MULTIPLIER = ("remote_multiplier", "Remote area adjustment")
