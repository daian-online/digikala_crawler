import yaml

class ConfigLoader:
    def __init__(self, config_path: str):
        self.config = None
        self.config_path = config_path
        
    def load(self) -> dict:
        if not self.config_path:
            return {}
        
        with open(self.config_file_path, "r", encoding="utf-8") as f:
            self.config = yaml.safe_load(f)

        return self.config

