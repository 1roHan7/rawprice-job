import logging
import sys

from rawprice_job.config import load_settings
from .price_loader import PriceLoader


def main() -> None:
    settings = load_settings(sys.argv[1] if len(sys.argv) > 1 else None)
    logging.basicConfig(
        level=settings.log_level,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )

    c = PriceLoader(settings.input_path).count_row()
    print(c)
