# Copyright 2013 Philip N. Klein
import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from vec import Vec


def list2vec(L):
    return Vec(set(range(len(L))), {k: L[k] for k in range(len(L))})


def zero_vec(D: set) -> Vec:
    return Vec(D, {})
