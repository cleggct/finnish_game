import pickle
import random
import argparse
import os

def load_sentences():
    with open("sentences.pkl", "rb") as f:
        sentences = pickle.load(f)
        return sentences

def load_words():
    with open("words.pkl", "rb") as f:
        words = pickle.load(f)
        return words

if __name__ == "__main__":
    sentences = load_sentences()
    words = load_words()

    parser = argparse.ArgumentParser(
        prog="Finnish Game",
        description="Finnish/English flash cards")

    parser.add_argument("--mode",
                        choices=["words", "sentences", "both"],
                        default="both",
                        help="Mode specifies whether to show words, sentences or both")

    args = parser.parse_args()
    if args.mode == "words":
        data = words
    elif args.mode == "sentences":
        data = sentences
    elif args.mode == "both":
        data = words + sentences
    else:
        parser.print_help()

    while(True):
        selection = data[random.randint(0, len(data))]
        os.system("cls" if os.name == "nt" else "clear")
        print(selection["finnish"])
        input()
        print(selection["english"])
        input()



