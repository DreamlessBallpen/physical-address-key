import json
import os

def export_dict_to_json(d, j_name_w_ext):
    if not isinstance(d, dict):
        raise TypeError("Value passed to <<d>> is not a dictionary")
    if not j_name_w_ext.endswith(".json"):
        raise Exception("File doesn't end with .json")
    with open(j_name_w_ext, "w") as file:
        json.dump(d, file, indent=4)
        
        
def export_data_to_txt_file(d, f_name_w_ext):
    if not isinstance(d, dict):
        raise TypeError("Value passed to <<d>> is not a dictionary")
    if not f_name_w_ext.endswith(".txt"):
        raise Exception("File doesn't end with .txt")
    with open(f_name_w_ext, "w") as file:
        data_out = str(d)
        file.write(data_out)
        
