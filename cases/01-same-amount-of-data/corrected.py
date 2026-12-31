"""CORRECTED VERSION. Does a program learn better from four places than from one?"""
import numpy as np
from data import report


def draw(chosen, n, rng):
    return chosen[rng.choice(len(chosen), size=n, replace=False)]


def sides(rest, rng):
    """The two sides of the comparison: {species: recordings to learn from}."""
    one, four = {}, {}
    for sp, places in rest.items():
        n = min(4, len(places[0]))          # what one place can give, both sides get
        one[sp] = draw(places[0], n, rng)
        four[sp] = draw(np.concatenate(places), n, rng)
    return one, four


if __name__ == "__main__":
    report(sides, "Training on 4 places instead of 1, with the same amount of data")
