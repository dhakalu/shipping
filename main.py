"""Entry point of the application"""
from decimal import Decimal
from typing import Literal
from src.domain import Order, Category, CustomerTier, DestinationZone, Price 
from src.strategies import StrategyFactory, ShippingStrategy 
from src.service import QuoteService
from src.config import ShippingSettings,YamlConfigLoader, ShippingOptions


def main():
    """testing entrypoint"""
    settings = ShippingSettings()
    yaml_loader = YamlConfigLoader()
    print(settings.config_path)
    shipping_config = yaml_loader.load(settings.config_path)
    available_strategies: dict[
        Literal[ShippingOptions.FLAT_RATE] | Literal[ShippingOptions.ECO] | Literal[ShippingOptions.EXPRESS] | Literal[ShippingOptions.WEIGHT_BASED], 
        ShippingStrategy] = {}
    for shipping_option in shipping_config.options:
       available_strategies[shipping_option.name] =  StrategyFactory.create(shipping_option)
    

    print("Hello from shipping-label-generation!")
    o = Order(
        Decimal("1.0"),
        2.0,
        [Category.HAZARDOUS, Category.FRAGILE],
        Price(10.0),
        CustomerTier.STANDARD,
        DestinationZone.REMOTE,
    )
    strategy = available_strategies[ShippingOptions.EXPRESS]
    service = QuoteService(strategy)
    print(service.get_quote(o))


if __name__ == "__main__":
    main()
