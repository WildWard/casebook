"""THE CHEAPEST CHECK. Did both sides get the same amount of data?"""
import numpy as np

import corrected
import wrong
from data import recordings, split

for version in (wrong, corrected):
    _, rest = split(recordings(seed=0))
    one, four = version.sides(rest, np.random.default_rng(0))

    same = all(len(one[sp]) == len(four[sp]) for sp in one)      # this line is the whole check

    count = [np.mean([len(r) for r in side.values()]) for side in (one, four)]
    print(f"{version.__name__ + '.py':13} recordings per species: {count[0]:.1f} from one place, "
          f"{count[1]:.1f} from four.  {'passes' if same else 'FAILS'}")
