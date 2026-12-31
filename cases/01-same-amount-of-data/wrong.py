"""WRONG VERSION. Does a program learn better from four places than from one?"""
import numpy as np
from data import report


def draw(places, k, rng):
    chosen = np.concatenate(places[:k])
    # equalise the number of training recordings per species across k, so only site variety changes
    pick = rng.choice(len(chosen), size=min(4, len(chosen)), replace=len(chosen) < 4)
    return chosen[pick]


def sides(rest, rng):
    """The two sides of the comparison: {species: recordings to learn from}."""
    one = {sp: draw(places, 1, rng) for sp, places in rest.items()}
    four = {sp: draw(places, 4, rng) for sp, places in rest.items()}
    return one, four


if __name__ == "__main__":
    report(sides, "Training on 4 places instead of 1, with the same amount of data")
