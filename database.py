# database.py

import json
import os

FILE_DATA = "users.json"


def load_data():
    """
    Membaca data user dari JSON
    """

    if not os.path.exists(FILE_DATA):
        return {"users": []}

    try:
        with open(FILE_DATA, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        return {"users": []}


def save_data(data):
    """
    Menyimpan data user ke JSON
    """

    with open(FILE_DATA, "w") as file:
        json.dump(data, file, indent=4)