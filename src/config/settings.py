from pydantic_settings import BaseSettings 
import os
from pathlib import Path 

def get_prject_root() -> str:
    return os.path.abspath(Path(__file__).parent.parent.parent.absolute())

class ShippingSettings(BaseSettings):
    app_name: str = "Shipping Service"
    root_path: str = get_prject_root()
    


    @property
    def config_path(self):
        return f"{self.root_path}/config.yaml"

