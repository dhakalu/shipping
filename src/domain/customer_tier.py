"""Customer Tier Enum"""

from enum import Enum, auto


class CustomerTier(Enum):
    """Customer's tier"""

    STANDARD = auto()
    GOLD = auto()
    PLATINUM = auto()
