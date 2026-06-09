from pathlib import Path
import yaml

def load_config(config_path: str):
    path = Path(config_path)

    with open(path, 'r') as file:
        config = yaml.safe_load(file)

    return config

