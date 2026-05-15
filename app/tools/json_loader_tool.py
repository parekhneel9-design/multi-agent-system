import json

def load_json_data():

    with open("data/research_data.json", "r") as file:
        data = json.load(file)

    return data