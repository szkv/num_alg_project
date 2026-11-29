import numpy as np
import time
import sys
from pathlib import Path
import matplotlib.pyplot as plt
from collections import Counter

code_path = Path(__file__).resolve().parent.parent / "code"
sys.path.append(str(code_path))

from helpers import load_bigmatrix, filter_possible_answers
from shannon_bot import shannon_bot, choose_best


bigmatrix = load_bigmatrix()

guess_ = range(bigmatrix.shape[0])
mystery_ = range(bigmatrix.shape[1])

def shanon_full(bigmatrix, guess_ , mystery_):
    avgs = []
    all_fails = []
    num_of_fails = 0
    for guess in guess_:
        num_guess = []
        for mystery in mystery_:
            count = shannon_bot(bigmatrix, [guess] , mystery)
            if count < 1:
                num_of_fails += 1
                all_fails.append((guess,mystery))
            else:    
                num_guess.append(count)
        avg = sum(num_guess) / len(num_guess)
        avgs.append(avg)
    return np.array(avgs), num_of_fails , np.array(all_fails) 

import numpy as np


def shanon_partial(bigmatrix, guess_, mystery_, top_n=100):
    n_mysteries = len(mystery_)
    results = []

    for guess in guess_:
        # A 'guess' kezdőszó színmintái az összes megadott titkos szóra
        patterns = bigmatrix[guess, mystery_]

        # Dobozolás és 1. körös entrópia kiszámítása
        counts = np.bincount(patterns, minlength=243)
        probs = counts[counts > 0] / n_mysteries
        entropy = np.sum(probs * np.log2(1.0 / probs))

        results.append((entropy, guess))

    # Csökkenő sorrend entrópia szerint -> az első top_n a 100 legjobb szó
    results.sort(reverse=True)
    return results[:top_n]

results = shanon_partial(bigmatrix, guess_, mystery_)
print("sp kész")
top_entropies = np.array([ent for ent, idx in results])
top_indices = np.array([idx for ent, idx in results])

top_avgs, top_fails, all_fails = shanon_full(bigmatrix, top_indices, mystery_)

np.savez(
    "top100_shannon_results.npz",
    entropies=top_entropies,
    indices=top_indices,
    avgs=top_avgs,
    fails=top_fails,
)