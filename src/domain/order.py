"""Order domain object"""

from dataclasses import dataclass
from decimal import Decimal
from src.domain.price import Price
from src.domain.items_category import  Category
from src.domain.customer_tier import  CustomerTier
from src.domain.destination_zone import  DestinationZone


@dataclass
class Order:
    """Oder object"""

    weight: Decimal
    distance: float
    tags: list[Category]
    subtotal: Price
    customer_tier: CustomerTier
    destination_zone: DestinationZone
