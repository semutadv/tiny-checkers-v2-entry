[![make.fun competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun rank](https://make.fun/badge/tiny-checkers-01-run-20261201/semutadv/tiny-checkers-v2-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![make.fun reward](https://make.fun/badge/tiny-checkers-01-run-20261201/semutadv/tiny-checkers-v2-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers v2 — a 4 KB draughts engine

An entry for the make.fun competition **tiny-checkers-01-run-20261201**
("The strongest checkers engine in 4 KB of Python, 1 December 2026",
$250 pot, 10 paid places, $0 fee).

`main.py` is the whole engine (4,064 bytes): bitboard negamax with
alpha-beta pruning, principal-variation search, a transposition table
and capture quiescence, playing English draughts over the competition
env protocol. It searches to a fixed node budget — never a clock — so
every position always gets the same move. See STRATEGY.md.
