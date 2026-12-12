import pandas as pd

def load_prices(path: str)-> int:
	r = pd.read_csv(path)
	return len(r)
	
