# Case 1: the same amount of data

| | |
|---|---|
| **Claim** | "In a controlled test, training on 4 sites instead of 1, with the same amount of data, added 18 points." It stood on the [WildWard](https://wildward.github.io) home page for nine weeks |
| **What the code did** | It took up to four recordings per species. That gave 4.0 on average from four places, but only 1.9 from one. And where a place had fewer than four, the same recording could be drawn twice. The comment above [the line](https://github.com/WildWard/batlab/blob/d94e3ef0999989a65b34263d2a345eebcd123e43/tools/site_curve.py#L52-L56) says that the numbers are equal |
| **What the tests said** | Nothing, there was no automated test. The interval was narrow, 14 to 22 |
| **Early signs** | Six hours after the sentence went online another test found "No gain" from new places. The log explained that away. Twelve days later a third test had the same fault, and only that one was repaired |
| **What found it** | A fresh AI session that read the script and repeated its draw 1,000 times |
| **Corrected version** | Two places against one, two recordings per species on both sides, neighbouring places counted as one: no gain to be seen (1 point worse, range from 17 worse to 15 better) |
| **Still open** | The repeat is small. With equal numbers alone two places are still 7 points better, with neighbouring places joined as well nothing is left. The true gain is not known |
| **Cheapest check** | One line that compares the number of recordings on both sides |
| **Who wrote the code** | The script with the fault: Claude Opus 5.5 in Claude Code, 24 October 2026. Found on 30 December 2026 by Claude Opus 5.6 |

The tests are in the public [test log](https://github.com/WildWard/batlab/blob/main/FINDINGS.md): Test 4 (first run, 16 points), Test 6 (the 18 points), Tests 10 and 13 (the early signs) and Test 18 (the repeat).

## Run it

You need Python 3 and numpy. It takes a few seconds.

```
python wrong.py
python corrected.py
python check.py
```

What you should see:

```
Training on 4 places instead of 1, with the same amount of data, adds 18 points (95% interval 17 to 19).
Training on 4 places instead of 1, with the same amount of data, adds 0 points (95% interval -2 to 1).
wrong.py      recordings per species: 2.0 from one place, 4.0 from four.  FAILS
corrected.py  recordings per species: 2.0 from one place, 2.0 from four.  passes
```

## What this example shows, and what it does not

The recordings here are **made up**. Most of the real ones have a licence (CC BY-NC-ND) that does not fit the open licence of this casebook. In this made-up world the place makes no difference at all, so the true gain is zero, and we know it. The wrong version still reports a clear gain with a narrow interval. All of it comes from the way the recordings are drawn: about 14 of the 18 points because four places give more recordings than one, the rest because of the repeats.

The one-line check only counts. It fails here because the numbers differ, but it would not notice repeats alone.

It shows how the fault works. It does not prove anything about bats, and it does not repeat the 18 points of the real test: the noise in `data.py` was set so that the false gain comes out about as large. The program here is also simpler than the real one, it only compares averages.
