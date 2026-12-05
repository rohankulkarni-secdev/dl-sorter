import shutil
import os
import json
from pathlib import Path 

conf = "./config.json"
if os.path.exists(conf):
    with open(conf, "r") as file:
        RULES = json.load(file)
else:
    print(f"Error: {conf} not found. Using empty rules.")
    RULES = {}


base_dir = Path.home() / "Downloads"
print(base_dir)
def sort_file(file_path):
    filename = os.path.basename(file_path)
    filename, ext = os.path.splitext(filename)
    ext = ext.lower()
    if ext in RULES:
            destination = os.path.join(base_dir,RULES[ext])
            if os.path.exists(destination):
                shutil.move(file_path, destination)
                print(f"Moved {file_path} to {destination}")

            else:
                os.mkdir(destination)
                shutil.move(file_path, destination)
                print(f"Moved {file_path} to {destination}")
                print(f"Moved {file_path} to {destination}")


        

