import numpy as np

import os
import json


# a projekt gyökere: a code mappa egy szinttel feljebb
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

with open(os.path.join(DATA, "hungarian-puzzles.json"), encoding="utf-8") as f:
    puzzles = json.load(f)

with open(os.path.join(DATA, "hungarian-word-letter-list.json"), encoding="utf-8") as f:
    wordlist = json.load(f)

print(type(puzzles), len(puzzles))
print(type(wordlist), len(wordlist))