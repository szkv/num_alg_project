import numpy as np
from collections import Counter
from helpers import load_bigmatrix




import os
import json


# a projekt gyökere: a code mappa egy szinttel feljebb
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

with open(os.path.join(DATA, "hungarian-puzzles.json"), encoding="utf-8") as f:
    puzzles = json.load(f)

with open(os.path.join(DATA, "hungarian-word-letter-list.json"), encoding="utf-8") as f:
    wordlist = json.load(f)

bigmatrix = load_bigmatrix() # first index is guess

print(type(puzzles), len(puzzles))
print(type(wordlist), len(wordlist))

#gyorsított pythonos módszer ( a helpersből lopva)
def filter_possible_answers(bigmatrix, guess_idx, pattern, possible_answers):

    mask = bigmatrix[guess_idx, possible_answers] == pattern
    
    return possible_answers[mask]



def place_scores(guesses, candidates):
    #"""Place frequency: how often does each letter appear at each position?"""
    L = len(candidates[0])
    freq = [Counter(w[i] for w in candidates) for i in range(L)]
    return np.array([sum(freq[i][l] for i, l in enumerate(g)) for g in guesses])

def best_guess(guesses, candidates):
    scores = place_scores(guesses, candidates)

    # tie-break: prefer guesses that are themselves possible solutions
    cand_set = {tuple(w) for w in candidates}
    bonus = np.array([tuple(g) in cand_set for g in guesses], dtype=float) * 0.5
    return int(np.argmax(scores + bonus))


rng = np.random.default_rng(42)   # a 42 a "seed": így minden futásnál ugyanaz a 100 szó jön ki
sample_idx = rng.choice(len(puzzles), size=100, replace=False)

#firstwords_idx = rng.choice(len(wordlist), size= 100, replace = False)

scores = place_scores(wordlist, puzzles)       # egy pontszám minden wordlist-szóra
firstwords_idx = np.argsort(-scores, kind="stable")[:100]   # a 100 legmagasabb pontszámú szó indexe

print([wordlist[i] for i in firstwords_idx[:10]])   # a legjobb 10 szó
print(scores[firstwords_idx[:10]])



roundtable = np.zeros((100, 100))

for a, i in enumerate(sample_idx):
    print(a, "/ 100")
    if a % 10 == 0:
        np.save(os.path.join(DATA, "roundtable_partial.npy"), roundtable)
    
    for b, n in enumerate(firstwords_idx):
        
        possiblesol = np.arange(len(puzzles))
        value = 0
        rounds = 0
        guess= n
        while rounds !=50: #the value in the bigmatrix is 242 if the guess and solution are the same word
            rounds+=1
            value= bigmatrix[guess][i]
            if value == 242:
                break
            
            possiblesol = filter_possible_answers(bigmatrix, guess, value, possiblesol)
            guess = best_guess(wordlist, [puzzles[j] for j in possiblesol])
            
        roundtable[a][b] = rounds


np.save(os.path.join(DATA, "roundtable.npy"), roundtable)
avg = roundtable.mean(axis=0)               # 100 elem: átlagos körszám kezdőszavanként

best10_pos = np.argsort(avg, kind="stable")[:10]    # a 10 legkisebb átlagú oszlop helye
best10_idx = firstwords_idx[best10_pos]             # ezek a wordlist-indexek

for pos, idx in zip(best10_pos, best10_idx):
    print("".join(wordlist[idx]), round(avg[pos], 3))





