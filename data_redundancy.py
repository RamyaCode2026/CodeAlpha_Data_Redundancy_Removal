
# CodeAlpha - Data Redundancy Removal System

import json
import os

FILE_NAME = "data.json"


def normalize_data(value):
    return " ".join(value.split()).casefold()


def load_data():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                data = json.load(file)

                if isinstance(data, list):
                    return data

                return []

        except (json.JSONDecodeError, OSError):
            return []

    return []


def save_data():
    with open(FILE_NAME, "w") as file:
        json.dump(data_list, file, indent=4)


def add_data(new_data):
    new_data = " ".join(new_data.split())

    if not new_data:
        print("Empty data is not allowed!")
        return

    if not any(char.isalnum() for char in new_data):
        print("Invalid data! Enter letters or numbers.")
        return

    new_key = normalize_data(new_data)

    for item in data_list:
        if normalize_data(item) == new_key:
            print("Duplicate data found! Not added.")
            return

    data_list.append(new_data)
    save_data()
    print("Data added successfully!")


data_list = load_data()

print("Welcome to Data Redundancy Removal System!")
print("Existing Data:", data_list)

while True:
    new_data = input("\nEnter data (or type exit): ")

    if new_data.strip().casefold() == "exit":
        break

    add_data(new_data)

print("\nFinal Database:")
print(data_list)

print("\nData saved successfully!")
