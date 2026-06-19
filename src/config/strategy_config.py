from pydantic import BaseModel, Field, ConfigDict
from decimal import Decimal
from typing import Any, Literal, Annotated, Union
from enum import Enum

class ShippingOptions(str, Enum):
    FLAT_RATE = "flat_rate"
    WEIGHT_BASED ="weight_based"
    ECO = "eco"
    EXPRESS ="express"

class BaseShippingConfig(BaseModel):
    base_fee: Decimal

class FlatRateConfigs(BaseShippingConfig):
    """Configurations to control behavior of flat rate shipping"""
    pass

class WeightBasedConfigs(BaseShippingConfig):
    """Configuration to control behavior of weight based shipping"""
    max_weight_kg: float 
    price_per_kg: Decimal 
    reject_overweight: bool 

class EcoCarrierConfigs(BaseShippingConfig):
    green_discount_percent: Decimal
    max_distance_km: float

class ExpressCarrierConfigs(BaseShippingConfig):
    fragile_surcharge: Decimal
    remote_multiplier: Decimal 
    supports_hazardous: bool 

class BaseShippingOption(BaseModel):
    description: str 
    available: bool 

class FlatRateShippingOption(BaseShippingOption):
    name: Literal[ShippingOptions.FLAT_RATE] = ShippingOptions.FLAT_RATE
    configs: FlatRateConfigs 
    
class WeightBasedOption(BaseShippingOption):
    name: Literal[ShippingOptions.WEIGHT_BASED] = ShippingOptions.WEIGHT_BASED
    configs: WeightBasedConfigs

class EcoCarrierOption(BaseShippingOption):
    name: Literal[ShippingOptions.ECO] = ShippingOptions.ECO
    configs: EcoCarrierConfigs

class ExpressCarrierOption(BaseShippingOption): 
    name: Literal[ShippingOptions.EXPRESS] = ShippingOptions.EXPRESS 
    configs: ExpressCarrierConfigs

# Combine options dynamically using Pydantic's structural discriminator
ShippingOptionUnion = Annotated[
    Union[
        FlatRateShippingOption,
        WeightBasedOption,
        EcoCarrierOption,
        ExpressCarrierOption
    ],
    Field(discriminator="name")
]


class ConditionalOperator(str, Enum):
    GTE = "gte"
    LTE = "lte"
    NOT_CONTAINS = "not_contains"

class PolicyCondition(BaseModel):
    field: str 
    operator: ConditionalOperator
    value: Any

class ShippingChoicePolicy(BaseModel):
    priority: int
    option: ShippingOptions 
    conditions: list[PolicyCondition]

    
class ShippingConfigs(BaseModel):
    model_config = ConfigDict(populate_by_name=True, arbitrary_types_allowed=True)
    options: list[ShippingOptionUnion]
    autopick_policy: list[ShippingChoicePolicy] = Field(alias="auto_pick_policy")


