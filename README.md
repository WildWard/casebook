# Right number, wrong sentence

Real mistakes from AI-assisted research software. Every case comes in two versions that run, the wrong one and the corrected one, together with the cheapest check that would have caught it.

| Case | The wrong sentence | What was wrong |
|---|---|---|
| [1. The same amount of data](cases/01-same-amount-of-data) | "Training on 4 sites instead of 1, with the same amount of data, added 18 points" | One side of the comparison had learned from fewer than half as many recordings |

**Where this stands.** Case 1 is a first example of the format, online since 31 December 2026. The plan is 16 cases: eight from my own project [WildWard](https://wildward.github.io) and eight from at least four other projects. Nobody from outside has reviewed anything here yet. If you would like to be the first, read [WANTED.md](WANTED.md).

**Who made it.** Antal Kiss, WildWard, together with Claude Opus 5.6, which wrote the example code and the first version of these texts.

**Licence.** Code: [MIT](LICENSE). Texts and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
