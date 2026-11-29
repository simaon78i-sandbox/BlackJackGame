import json

def load_data(extra_data):
    data = fetch_data()
    data.append(extra_data)
    with open("data.json", "w",encoding = "utf-8") as js:
        json.dump(data, js,indent=2,ensure_ascii=False)

def fetch_data():
    with open("data.json", "r",encoding = "utf-8") as js:
        data = json.load(js)
    return data

