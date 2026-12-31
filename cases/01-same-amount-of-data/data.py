"""Made-up recordings for this case. Why not the real ones: see the README.

Every species has its own centre, every recording is that centre plus noise.
The place a recording comes from changes NOTHING here. So the true gain from
learning in more places is zero, and we know it, because we built it that way.
"""
import numpy as np

SPECIES, PLACES, FEATURES = 23, 5, 32
NOISE = 2.2   # chosen so that the false gain is about as large as the real one was (18 points)


def recordings(seed):
    """Returns {species: [recordings of place 1, recordings of place 2, ...]}."""
    rng = np.random.default_rng(seed)
    out = {}
    for sp in range(SPECIES):
        centre = rng.normal(size=FEATURES)
        # one place has about two recordings of a species on average, as in the real test
        counts = rng.choice([1, 2, 3, 4], size=PLACES, p=[0.45, 0.30, 0.15, 0.10])
        out[sp] = [centre + NOISE * rng.normal(size=(n, FEATURES)) for n in counts]
    return out


def score(train, test):
    """Share of test recordings whose nearest species mean is the right one."""
    names = sorted(train)
    means = np.stack([np.mean(train[sp], axis=0) for sp in names])
    right = total = 0
    for sp in names:
        distance = ((test[sp][:, None, :] - means[None]) ** 2).sum(axis=2)
        right += (distance.argmin(axis=1) == names.index(sp)).sum()
        total += len(test[sp])
    return right / total


def split(world):
    """One place per species is kept for the test, the other four are there to learn from."""
    return {sp: p[0] for sp, p in world.items()}, {sp: p[1:] for sp, p in world.items()}


def report(sides, sentence, repeats=200):
    gain = []
    for seed in range(repeats):
        test, rest = split(recordings(seed))
        one, four = sides(rest, np.random.default_rng(1000 + seed))
        gain.append(100 * (score(four, test) - score(one, test)))
    gain, rng = np.array(gain), np.random.default_rng(0)
    low, high = np.percentile([rng.choice(gain, len(gain)).mean() for _ in range(2000)], [2.5, 97.5])
    print(f"{sentence}, adds {round(gain.mean())} points (95% interval {round(low)} to {round(high)}).")
