import json
import pickle

with open("fineng-json.json", "r", encoding="UTF-8") as f:
    data = json.load(f)

sentences = [
    {
        "finnish": v[0]["fin"],
        "english": v[1]["eng"]
    }
    for k, v in data.items() if k.isdigit() and "fin" in v[0] and "eng" in v[1]
]

with open("sentences.pkl", "wb") as f:
    pickle.dump(sentences, f)
