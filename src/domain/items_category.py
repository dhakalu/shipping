"""Item categories"""

from enum import Enum


class Category(Enum):
    """Tags for items"""

    FRAGILE = "fragile"
    HAZARDOUS = "hazardous"
    PERISHABLE = "perishable"
    OVERSIZED = "oversized"
