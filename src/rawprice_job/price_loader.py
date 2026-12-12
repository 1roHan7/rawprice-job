import logging

import pandas as pd

logger = logging.getLogger(__name__)


class PriceLoader:
    def __init__(self, path: str) -> None:
        self.path = path

    def read(self) -> pd.DataFrame:
        try:
            return pd.read_csv(self.path)
        except FileNotFoundError:
            logger.error("Vendor file missing: %s", self.path)
            raise

    def count_row(self) -> int:
        df = self.read()
        count = len(df)
        logger.info("Loaded %s rows from %s", count, self.path)
        return count
