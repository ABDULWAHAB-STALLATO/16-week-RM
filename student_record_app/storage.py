import json
import os
# folder where THIS file (storage.py) is located
BASE_DIR = os.path.dirname(__file__)
# full path to students.json in the same folder as storage.py
FILE_PATH = os.path.join(BASE_DIR, "students.json")

def load_data():
    if not os.path.exists(FILE_PATH):
        return []  # no file yet → start with empty list

    with open(FILE_PATH, "r") as f:
        return json.load(f)
def save_data(data):
    with open(FILE_PATH, "w") as f:
        json.dump(data, f, indent=4)
