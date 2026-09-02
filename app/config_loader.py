import yaml
from pathlib import Path

class ConfigLoader:
    def __init__(self, config_path: str):
        self.config = None
        self.config_path = Path(config_path).resolve()
        

    def load(self):
        with open(self.config_path, "r", encoding="utf-8") as f:
            self.config = yaml.safe_load(f)

        return self.config

