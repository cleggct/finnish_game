import json
import pickle

with open("fi.json", "r", encoding="UTF-8") as f:
    data = json.load(f)

word_list = data["words"]

words = [
    {
        "finnish": v["targetWord"],
        "english": v["englishWord"]
    }
    for v in data["words"]
]

print(words)

with open("words.pkl", "wb") as f:
    pickle.dump(words, f)
