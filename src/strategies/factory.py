
from src.config.strategy_config import ShippingOptionUnion, ShippingOptions
from src.strategies.base import ShippingStrategy
from src.strategies.flat_rate import FlatRateStrategy
from src.strategies.weighted import WeightBasedStrategy
from src .strategies.eco_carrier import EcoCarrierStrategy
from src.strategies.express_carrier import ExpressCarrierStrategy
from src.domain import Price, Percentage

class StrategyFactory:

    @staticmethod
    def create(option: ShippingOptionUnion) -> ShippingStrategy:
        if (option.name == ShippingOptions.FLAT_RATE):
            configs = option.configs
            return FlatRateStrategy(base_fee=Price(configs.base_fee))
        elif (option.name == ShippingOptions.WEIGHT_BASED):
            configs = option.configs
            return WeightBasedStrategy(
                base_fee=Price(configs.base_fee),
                fee_per_kg=Price(configs.price_per_kg),
                heavy_cap_kg=configs.max_weight_kg,
                reject_overweight=configs.reject_overweight
            )
        elif (option.name == ShippingOptions.ECO):
            configs = option.configs
            return EcoCarrierStrategy(
                base_fee=Price(configs.base_fee),
                green_discount_percent=Percentage(configs.green_discount_percent),
                max_distance_km=configs.max_distance_km
            )
        elif option.name == ShippingOptions.EXPRESS:
            configs = option.configs
            return ExpressCarrierStrategy(
                base_fee=Price(configs.base_fee),
                fragile_sub_charge=Price(configs.fragile_surcharge),
                remote_multiplier=Percentage(configs.remote_multiplier),
                supports_hazardous=configs.supports_hazardous
            )
        else:
            raise ValueError("")
        