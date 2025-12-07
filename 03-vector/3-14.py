import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.plotting import plot

# Problem 3.14.8
# (a)
L = [
    [-1.5, 2],
    [3, 0],
]

plot(L, 4)

# (b)
L = [
    [2, 1],
    [-2, 2],
]

plot(L, 4)

# Problem 3.14.10
