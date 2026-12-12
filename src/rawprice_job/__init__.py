import sys
import logging
from .price_loader import PriceLoader 
def main()->None:
    logging.basicConfig(
			level=logging.INFO,
			format="%(asctime)s %(levelname)s %(name)s: %(message)s",
		)			

    path= sys.argv[1] if len(sys.argv) > 1 else "prices.csv"
    c=PriceLoader(path).count_row()
    print(c)

    
