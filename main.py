from sources import raw_addresses_filename, raw_columns_treatment_filename
from readers import read_address_file, read_json_file

if __name__ == "__main__":
    # First part: Data ingestion
    
    ## Select the columns that we've identifed for usage here. These are in the file specified in "raw_columns_treatment_filename", saved as a .json file.
    raw_addresses = read_address_file(raw_addresses_filename)
    raw_columns_policy_config = read_json_file(raw_columns_treatment_filename)
    selected_cols = [x for x, y in raw_columns_policy_config.items() if y == "use"]
    # Note that we're not using a copy for now, in an effort to optimize.
    wkg_addresses_df = raw_addresses.loc[:,selected_cols]
    
    
    # Print current state of our 'pipeline'
    print(wkg_addresses_df.head())