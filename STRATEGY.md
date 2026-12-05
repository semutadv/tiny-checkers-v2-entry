# Strategy

## Representation
Four Python integers as bitboards over the 32 dark squares (black men,
black kings, white men, white kings). Step and jump targets for every
square and direction are precomputed at startup, so move generation is
table lookups plus bit operations. Captures are found by a depth-first
jump walk per piece (a jump that can continue must continue; crowning
ends the move); if any capture exists, captures are the only moves
generated, as the rules require.

## Search
Negamax with alpha-beta windows. A transposition table keyed on the
four bitboards stores depth, value, bound flag and best move (ordered
first at the next visit); the move that caused a cutoff is kept as a
killer and ordered next. Captures are ordered by the value of the
pieces they take; quiet moves by the destination's piece-square value.

At depth 0, if the side to move has a capture the search continues
on captures only (forced, and each removes a piece, so quiescence
terminates). A side
with no legal move scores as a loss, discounted by ply so faster wins
are preferred; 40 plies without a capture score as the rules' draw.

## Evaluation
Material (man 100, king 300) plus piece-square tables: men are paid
for advancing, steeply on the last two ranks, with a central
premium; kings for the centre. Tables are written
from Black's side and mirrored for White. As pieces come off, the
score is amplified slightly, so material counts more as the
endgame nears.

## Time discipline
The engine never reads a clock. Each move searches iteratively from
depth 2 up to a fixed node budget that depends only on how many
pieces remain (10,000 nodes with a full board, 16,000 in the
middlegame, 26,000 in the endgame), and keeps the last completed
iteration's move when the budget runs out. The same position always
gets the same move — live and on replay — while total thinking stays
inside the trial's 360 s (~0.21 s per move on average, worst < 1 s).
