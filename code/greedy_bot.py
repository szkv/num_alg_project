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

import time

# ---------- encode letters as integers (done once) ----------
letters = sorted({l for w in wordlist for l in w} | {l for w in puzzles for l in w})
lid = {l: k for k, l in enumerate(letters)}
NL = len(letters)

W = np.array([[lid[l] for l in w] for w in wordlist])   # (8543, 5)
P = np.array([[lid[l] for l in w] for w in puzzles])    # (955, 5)

# for each wordlist word: its index in puzzles, or -1 if it is not a possible solution
word_to_puz = {tuple(w): j for j, w in enumerate(puzzles)}
sol_of_word = np.array([word_to_puz.get(tuple(w), -1) for w in wordlist])
in_sol = sol_of_word >= 0

def best_guess_fast(possiblesol):
    """Same logic as best_guess: place-frequency score + 0.5 bonus for possible solutions."""
    sc = np.zeros(len(wordlist))
    for pos in range(W.shape[1]):
        counts = np.bincount(P[possiblesol, pos], minlength=NL)
        sc += counts[W[:, pos]]
    cand_mask = np.zeros(len(puzzles), dtype=bool)
    cand_mask[possiblesol] = True
    bonus = np.zeros(len(wordlist))
    bonus[in_sol] = cand_mask[sol_of_word[in_sol]] * 0.5
    return int(np.argmax(sc + bonus))

cache = {}   # candidate set -> next guess

def play(first, target, max_rounds=50):
    possiblesol = np.arange(len(puzzles))
    guess = first
    for rounds in range(1, max_rounds + 1):
        value = bigmatrix[guess, target]
        if value == 242:
            return rounds
        possiblesol = filter_possible_answers(bigmatrix, guess, value, possiblesol)
        key = possiblesol.tobytes()
        if key not in cache:
            cache[key] = best_guess_fast(possiblesol)
        guess = cache[key]
    return max_rounds

# ---------- the run ----------
N_FIRST = 1000
scores = place_scores(wordlist, puzzles)
firstwords_idx = np.argsort(-scores, kind="stable")[:N_FIRST]

avg = np.zeros(N_FIRST)
t0 = time.time()
for b, n in enumerate(firstwords_idx):
    rounds_list = [play(n, t) for t in range(len(puzzles))]   # ALL mystery words
    avg[b] = np.mean(rounds_list)
    if b % 10 == 0:
        print(b, "/", N_FIRST, "| elapsed:", round(time.time() - t0), "s")

# ---------- ranking and saving ----------
order = np.argsort(avg, kind="stable")          # smallest average first

out_path = os.path.join(DATA, "greedy_place_ranking.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write("rank\tword\taverage_rounds\tplace_score\n")
    for rank, k in enumerate(order, start=1):
        idx = firstwords_idx[k]
        f.write(f"{rank}\t{''.join(wordlist[idx])}\t{avg[k]:.4f}\t{scores[idx]}\n")

np.save(os.path.join(DATA, "greedy_place_avg.npy"), avg)
print("saved to", out_path)


#rng = np.random.default_rng(42)   # a 42 a "seed": így minden futásnál ugyanaz a 100 szó jön ki
#sample_idx = rng.choice(len(puzzles), size=100, replace=False)


#scores = place_scores(wordlist, puzzles)       # egy pontszám minden wordlist-szóra
#firstwords_idx = np.argsort(-scores, kind="stable")[:100]   # a 100 legmagasabb pontszámú szó indexe

#print([wordlist[i] for i in firstwords_idx[:10]])   # a legjobb 10 szó
#print(scores[firstwords_idx[:10]])



#roundtable = np.zeros((100, 100))

#for a, i in enumerate(sample_idx):
    #print(a, "/ 100")
    #if a % 10 == 0:
        #np.save(os.path.join(DATA, "roundtable_partial.npy"), roundtable)
    
    #for b, n in enumerate(firstwords_idx):
        
        #possiblesol = np.arange(len(puzzles))
        #value = 0
        #rounds = 0
        #guess= n
        #while rounds !=50: #the value in the bigmatrix is 242 if the guess and solution are the same word
            #rounds+=1
            #value= bigmatrix[guess][i]
            #if value == 242:
                #break
            
            #possiblesol = filter_possible_answers(bigmatrix, guess, value, possiblesol)
            #guess = best_guess(wordlist, [puzzles[j] for j in possiblesol])
            
        #roundtable[a][b] = rounds


#np.save(os.path.join(DATA, "roundtable.npy"), roundtable)
#avg = roundtable.mean(axis=0)               # 100 elem: átlagos körszám kezdőszavanként

#best10_pos = np.argsort(avg, kind="stable")[:10]    # a 10 legkisebb átlagú oszlop helye
#best10_idx = firstwords_idx[best10_pos]             # ezek a wordlist-indexek

#for pos, idx in zip(best10_pos, best10_idx):
    #print("".join(wordlist[idx]), round(avg[pos], 3))





