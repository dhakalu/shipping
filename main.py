"""Entry point of the application"""
from decimal import Decimal

from src.domain import Order, Category, CustomerTier, DestinationZone, Price, Percentage
from src.strategies import ShippingStrategy, ExpressCarrierStrategy, EcoCarrierStrategy
from src.service import QuoteService


def main():
    """testing entrypoint"""
    strategies: dict[str, ShippingStrategy] = {
        "express_carrier": ExpressCarrierStrategy(
            base_fee=Price(10.00),
            fragile_sub_charge=Price(4.00),
            remote_multiplier=Percentage(0.35),
            supports_hazardous=True,
        ),
        "eco_carrier": EcoCarrierStrategy(
            base_fee=Price(10.0),
            green_discount_percent=Percentage(0.10),
            max_distance_km=1200,
        ),
    }

    print("Hello from shipping-label-generation!")
    o = Order(
        Decimal("1.0"),
        2.0,
        [Category.HAZARDOUS, Category.FRAGILE],
        Price(10.0),
        CustomerTier.STANDARD,
        DestinationZone.REMOTE,
    )
    strategy = strategies["express_carrier"]
    service = QuoteService(strategy)
    print(service.get_quote(o))


if __name__ == "__main__":
    main()
