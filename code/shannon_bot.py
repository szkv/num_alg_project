import numpy as np
import math
from numba import njit
from helpers import load_bigmatrix, filter_possible_answers

bigmatrix = load_bigmatrix()
'''
def choose_best(bigmatrix, possibel_answers):
    best_guess = -1
    best_entropy = -1.0
    num_all_g = len(possibel_answers)
    patterns = []
    
    for g_i in range(bigmatrix.shape[0]):
        patterns = []   
        
        for a_i in possibel_answers :
            patterns.append(bigmatrix[g_i, a_i])

        counts = np.bincount(patterns, minlength=243)
        probs = counts[counts > 0] / num_all_g

        entropy = np.sum(probs * np.log2(1.0 / probs))
        if entropy > best_entropy:
            best_entropy = entropy
            best_guess = g_i
    
    return (best_entropy, best_guess)
'''

@njit
def choose_best(bigmatrix, possible_answers):
    n_guesses = bigmatrix.shape[0]
    n_answers = len(possible_answers)
    best_guess = -1
    best_entropy = -1.0
    counts = np.zeros(243, dtype=np.int32)

    for g_i in range(n_guesses):
        counts[:] = 0
        for j in range(n_answers):
            counts[bigmatrix[g_i, possible_answers[j]]] += 1

        entropy = 0.0
        for k in range(243):
            c = counts[k]
            if c > 0:
                p = c / n_answers
                entropy -= p * math.log2(p)

        if entropy > best_entropy:
            best_entropy = entropy
            best_guess = g_i

    return best_entropy, best_guess

def shannon_bot(bigmatrix, starting, mystery, ):
     pos_answers = np.arange(bigmatrix.shape[1])
     guess_num = 0
     
     # végig nézük a meg adat kezdő szavakat
     if len(starting) >= 1:
          for i in starting:
               pattern = bigmatrix[i, mystery]
               pos_answers = filter_possible_answers(bigmatrix,i , pattern , pos_answers )
               guess_num += 1
               if pattern == 242:  # Csupa zöld -> eltaláltuk!
                return guess_num 
     
     while guess_num < 6 :
          guess_num += 1
          
          if len(pos_answers) == 1 :
            return guess_num
          
          else:
            
            _,guess_word = choose_best(bigmatrix, pos_answers)
            pattern = bigmatrix[guess_word,mystery ]
            
            if pattern == 242:
                return guess_num

            pos_answers = filter_possible_answers(bigmatrix, guess_word , pattern , pos_answers)
     return 8

def shanon_full(bigmatrix, guess_ , mystery_):
    avgs = []
    all_fails = []
    num_of_fails = 0
    for guess in guess_:
        print("megy")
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

def shanon_partial(bigmatrix, guess_, mystery_, top_n):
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
    results.sort(reverse=False)
    return results[:top_n]

def shannon_p_f_top(bigmatrix, guess_, mystery_ , top_n):
    results = shanon_partial(bigmatrix, guess_, mystery_, top_n)
    print("sp kész")
    top_entropies = np.array([ent for ent, idx in results])
    top_indices = np.array([idx for ent, idx in results])

    top_avgs, top_fails, all_fails = shanon_full(bigmatrix, top_indices, mystery_)
    return top_entropies, top_indices,  top_avgs, top_fails, all_fails

