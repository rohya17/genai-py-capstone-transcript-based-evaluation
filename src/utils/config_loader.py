# imports
import os # for checking path
import json # for loading config.json file

def load_config(config_path="config/config.json"):

    if not os.path.exists(config_path):
        raise ValueError(f"Invalid file path '{config_path}', file not found")

    with open(config_path, 'r') as file:
        config = json.load(file)

    print(f"-> Loaded config file {config_path} with data {config}")
    return config

# test method call
# load_config()