[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/budakjalanannet-create/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/budakjalanannet-create/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# 4 KB Python checkers engine

An English draughts engine in 4,096 bytes of Python for the make.fun bounty
[The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).

Bitboard negamax alpha-beta with a transposition table, iterative deepening
budgeted by node count (never the clock, so replays match), capture-only
quiescence, forced-move extensions, and MVV-style capture ordering.
Evaluation: material (king 185), advancement and centre piece-square terms,
back-rank guards, and king centrality. Node budget grows as pieces come off.
