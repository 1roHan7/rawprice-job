import os 
from dataclasses import dataclass

@dataclass(frozen=True)
class Settings:
    input_path: str
    log_level: str

def load_settings(cli_path: str| None=None) -> Settings:
    if cli_path is not None:
        input_path = cli_path
    else:
        input_path = os.environ.get("RAWPRICE_INPUT_PATH")

    if input_path is None:
        
        raise ValueError("RAWPRICE_INPUT_PATH is not set and no path was given")
    log_level = os.environ.get("RAWPRICE_LOG_LEVEL","INFO")

    return Settings(input_path=input_path, log_level=log_level)
