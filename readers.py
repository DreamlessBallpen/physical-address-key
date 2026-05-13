# Reader module for address data. So the thing to figure out, even before this, is what the format of our data would be from, for ingestion.
# Let's search around.

# For now, let's assume that one thing we can take in is a csv file.

import pandas as pd

def read_address_file(fpath):
	return pd.read_csv(fpath, dtype=str)
