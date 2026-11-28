import numpy as np
from pathlib import Path


    # A kérdés szó sorából kivesszük a jelenlegi lehetséges válaszok oszlopait,
    # azzal hogy megnézzük, hol egyezik a minta
def filter_possible_answers(bigmatrix, guess_idx, pattern, possible_answers):
    c_possible_answers = []
    for i in possible_answers:
        if bigmatrix[guess_idx, i] == pattern :
            c_possible_answers.append(i)
    return np.array(c_possible_answers)

'''
#gyorsított pythonos módszer
def filter_possible_answers(bigmatrix, guess_idx, pattern, possible_answers):

    mask = bigmatrix[guess_idx, possible_answers] == pattern
    
    return possible_answers[mask]
'''


def load_bigmatrix():
   
    project_root = Path(__file__).resolve().parent.parent
    matrix_path = project_root / "data" / "bigmatrix.npy"
   
    return np.load(matrix_path)