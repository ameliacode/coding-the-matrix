import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np

from utils.vec import Vec


def lin_comb(vlist: list, clist: list):
    return sum([coeff * v for coeff, v in zip(clist, vlist)])


# Quiz 3.9.4
def list_dot(u: list, v: list) -> float:
    return sum([a * b for a, b in zip(u, v)])


D = {"radio", "sensor", "memory", "CPU"}
rate = Vec(D, {"radio": 0.1, "sensor": 0.004, "memory": 0.06, "CPU": 0.0025})
duration = Vec(D, {"radio": 0.2, "sensor": 0.5, "memory": 1.0, "CPU": 1.0})
print(rate * duration)

# Example 3.9.8
duration1 = Vec(D, {"radio": 0.2, "sensor": 0.5, "memory": 1.0, "CPU": 1.0})
duration2 = Vec(D, {"sensor": 0.2, "CPU": 0.4})
duration3 = Vec(D, {"CPU": 0.1, "memory": 0.3})
joule = [0.11195, 0.00152, 0.02422]


# Quiz 3.9.9
# duration * rate = joule
test_0 = Vec(D, {"radio": 1.0, "sensor": 1.0, "memory": 0, "CPU": 0})  # duration
test_1 = Vec(D, {"radio": 2.0, "sensor": 1.0})
test_2 = Vec(D, {"memory": 1.0, "CPU": 1.0})
test_3 = Vec(D, {"CPU": 1.0})
joule = [1.5, 2.5, 1.5, 1]


def solve(x: list, b: list):
    D_list = sorted(x[0].D)
    A = [[vec.f.get(c, 0) for c in D_list] for vec in x]
    x = np.linalg.solve(A, b)
    return Vec(D, dict(zip(D_list, x)))


print(solve([test_0, test_1, test_2, test_3], joule))  # rate
