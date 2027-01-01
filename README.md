# Grid Escape Sprint: Fastest Exact Solver Wins

Entry for the make.fun bounty
[u-kin-grid-escape-sprint-fastest-exact-solver-wins-2cc01c15](https://make.fun/bounty/u-kin-grid-escape-sprint-fastest-exact-solver-wins-2cc01c15).

`main.py` (Python 3.13, standard library only) reads a batch of digit
grids and prints the cheapest 4-directional path cost from the top-left
to the bottom-right cell of each grid, where stepping into a cell costs
its digit.

The solver is a bidirectional Dial search: edge weights are digits
1..9, so a small circular array of buckets replaces the heap on both
sides, and each grid is laid out flat with a pinned border so neighbour
relaxations need no bounds checks. The two searches alternate on the
cheaper frontier and stop once the frontier distances reach the best
meeting cost.
