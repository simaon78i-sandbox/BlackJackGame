import json

def load_data(extra_data):
    data = fetch_data()
    data.append(extra_data)
    with open("data.json", "w") as js:
        json.dump(data, js)

def fetch_data():
    with open("data.json", "r") as js:
        data = json.load(js)
    return data

