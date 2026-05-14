# Reader module for address data. So the thing to figure out, even before this, is what the format of our data would be from, for ingestion.
# Let's search around.

# For now, let's assume that one thing we can take in is a csv file.

import pandas as pd
import json

def read_address_file(fpath):
	return pd.read_csv(fpath, dtype=str)

def read_json_file(fpath):
    with open(fpath) as file:
        json_object = json.load(file)
    return json_object