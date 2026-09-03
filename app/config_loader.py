import yaml

class ConfigLoader:
    def __init__(self, config_file_path: str):
        self.config = None
        self.config_file_path = config_file_path
        

    def load(self):
        with open(self.config_file_path, "r", encoding="utf-8") as f:
            self.config = yaml.safe_load(f)

        return self.config

