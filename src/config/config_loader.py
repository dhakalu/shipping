from typing import Protocol
from src.config.strategy_config import ShippingConfigs
from yaml import safe_load as load_yaml 

class ConfigLoader(Protocol):

    def load(self, config_path: str) -> ShippingConfigs:
        """load confilguration for a file"""
        ...

class YamlConfigLoader:
    """load configuration from a yaml file"""

    def load(self, config_path: str) -> ShippingConfigs:

        with open(config_path, "r") as f:
            content = f.read()
            parsed_yamal = load_yaml(content)
            shipping_config = parsed_yamal.get("shipping", parsed_yamal)
            return ShippingConfigs(**shipping_config)