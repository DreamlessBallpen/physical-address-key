from sources import raw_addresses_filename
from readers import read_address_file

if __name__ == "__main__":
    df = read_address_file(raw_addresses_filename)
    print(df.head())
