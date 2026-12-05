import numpy as np
import time
import sys
from pathlib import Path
import matplotlib.pyplot as plt
from collections import Counter

code_path = Path(__file__).resolve().parent.parent / "code"
sys.path.append(str(code_path))

from helpers import load_bigmatrix

from shannon_bot import shannon_p_f_top


bigmatrix = load_bigmatrix()

guess_ = range(bigmatrix.shape[0])
mystery_ = range(bigmatrix.shape[1])
top_n = 10


top_entropies,top_indices, top_avgs, top_fails, all_fails = shannon_p_f_top(bigmatrix,guess_, mystery_, top_n)

np.savez(
    "last10_shannon_results.npz",
    entropies=top_entropies,
    indices=top_indices,
    avgs=top_avgs,
    fails=top_fails,
)