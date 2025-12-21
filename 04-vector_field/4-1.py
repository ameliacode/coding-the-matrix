import os
import sys

import numpy as np

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.GF2 import one
from utils.vec import Vec


# Quiz 4.1.7
def lin_comb(vlist: list, clist: list):
    return sum([coeff * v for coeff, v in zip(clist, vlist)])


D = {"metal", "concrete", "plastic", "water", "electricity"}
vlist = [
    Vec(D, {"concrete": 1.3, "plastic": 0.2, "water": 0.8, "electricity": 0.4}),
    Vec(D, {"plastic": 1.5, "water": 0.4, "electricity": 0.3}),
    Vec(D, {"metal": 0.25, "water": 0.2, "electricity": 0.7}),
    Vec(D, {"plastic": 0.3, "water": 0.7, "electricity": 0.5}),
    Vec(D, {"metal": 0.15, "plastic": 0.5, "water": 0.4, "electricity": 0.8}),
]
clist = [240, 55, 150, 133, 90]

print(lin_comb(vlist, clist))


def solve(x: list, b: list):
    D_list = sorted(x[0].D)
    A = [[vec.f.get(c, 0) for c in D_list] for vec in x]
    x = np.linalg.solve(A, b)
    return Vec(D, dict(zip(D_list, x)))


print(solve(vlist, [51, 312, 215, 373, 356]))

# Example 4.1.9

s = {
    (0, 0): one,
    (0, 1): one,
    (0, 2): one,
    (0, 3): one,
    (0, 4): 0,
    (1, 0): one,
    (1, 1): one,
    (1, 2): one,
    (1, 3): 0,
    (1, 4): one,
    (2, 0): one,
    (2, 1): one,
    (2, 2): one,
    (2, 3): 0,
    (2, 4): one,
    (3, 0): 0,
    (3, 1): 0,
    (3, 2): 0,
    (3, 3): one,
    (3, 4): one,
    (4, 0): one,
    (4, 1): one,
    (4, 2): 0,
    (4, 3): one,
    (4, 4): one,
}
