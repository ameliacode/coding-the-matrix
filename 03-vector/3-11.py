import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.triangular import triangular_solve_n
from utils.vecutil import list2vec

# Exercise 3.11.4
rowlist = [list2vec([1, -3, -2]), list2vec([0, 2, 4]), list2vec([0, 0, -10])]
b = [7, 4, 12]
print(triangular_solve_n(rowlist, b))
