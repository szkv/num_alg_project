
import numpy as np
import matplotlib.pyplot as plt


def compare(guess, fix):
    n = len(fix)
    marks = [0] * n
    remaining = {}  # a fix szó nem zöld betűi és darabszámuk

    # 1. menet: zöldek
    for i in range(n):
        if guess[i] == fix[i]:
            marks[i] = 2
        else:
            remaining[fix[i]] = remaining.get(fix[i], 0) + 1

    # 2. menet: sárgák, csak amíg van szabad betű
    for i in range(n):
        if marks[i] == 0 and remaining.get(guess[i], 0) > 0:
            marks[i] = 1
            remaining[guess[i]] -= 1

    # 3-as számrendszerű kód, az első betű a legnagyobb helyiértékű
    result = 0
    for m in marks:
        result = result * 3 + m
    return result
# ezt ne futtasd le, mert csak arra használtam, hogy meg legyen a mátrix, de a szólistát nem másoltam vissza ide, mert hosszú.
bigmatrix = np.zeros((len(allword), len(allword))) # compares m to n, m is the guess
for m in range (len(allword)):
  for n in range (len(allword)):
    bigmatrix[m][n] = compare(allword[m], allword[n])

np.save("bigmatrix.npy", bigmatrix)




    
