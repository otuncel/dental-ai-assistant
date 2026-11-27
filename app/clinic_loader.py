import json


def load_clinic_data():

    with open(
        "data/clinic.json",
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)