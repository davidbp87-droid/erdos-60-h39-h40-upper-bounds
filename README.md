# Erdős Problem #60 — finite partial: h(39) ≤ 2 and h(40) ≤ 5

**Status: PARTIAL (finite upper bounds only).** This does not solve
Erdős Problem #60, is not a complete solution, and is not eligible
for any prize (the problem carries no prize in the teorth database).
The asymptotic question already has a reported Lean disproof by
others (Mira Leung, Palomar registry 2026-12-09; Howe–Huffman–
Kohlmeyer–Kruer, Hexagon 2611.00751); nothing here touches it.

## Problem statement

Erdős Problem #60 asks: does every graph on n vertices with more
than ex(n; C4) edges contain ≫ n^{1/2} copies of C4, where
ex(n; C4) is the maximum number of edges in an n-vertex C4-free
graph?

Following Qiao–Zhan (arXiv:2001.11723) and the Erdős Problem a Day
submission 42bexr (VERIFIED 2026-12-23), define

  h(n) = min { #C4(G) : |V(G)| = n, |E(G)| = ex(n; C4) + 1 }.

Known before this package: h(n) = 1 for n ∈ {22, 24, 32, 33, 38}
(22 previously known), h(n) = 2 exactly for n ∈ {19, 25, 26, 27, 36,
37}, 2 ≤ h(n) ≤ 3 for n ∈ {20, 21, 23, 28, 29, 34, 35}, and
2 ≤ h(n) ≤ 4 for n ∈ {30, 31} (EPAD 42bexr, extending the table
to n ≤ 38). No values at n = 39 or n = 40 were found in the
novelty search (see NOVELTY.md).

## Result

Explicit witness graphs (in `witnesses.json`) show:

- **h(39) ≤ 2**: a 39-vertex graph with 123 = ex(39; C4) + 1 edges
  (ex(39; C4) = 122, OEIS A006855) containing exactly 2 four-cycles.
  Hence h(39) ∈ {1, 2}.
- **h(40) ≤ 5**: a 40-vertex graph with 128 = ex(40; C4) + 1 edges
  (ex(40; C4) = 127, OEIS A006855) containing exactly 5 four-cycles.
  Hence h(40) ∈ {1, 2, 3, 4, 5}.

No lower bound beyond h(n) ≥ 1 is claimed: whether h(39) = 1
(equivalently, whether some extremal C4-free graph on 39 vertices
has a non-edge lying on exactly one 3-path) is not decided here,
and the Afzaly–McKay extremal census used for lower bounds at
n ≤ 37 is not complete at n = 39, 40.

## Method

Simulated annealing (`anneal.c`) over graphs with a fixed number of
edges E = ex(n; C4) + 1: swaps of one edge with one non-edge,
objective = number of 4-cycles, delta computed by counting 3-paths
between the swapped pair's endpoints. Checkpoints were written
atomically on every improvement. Seeds: n=39 seed 39 (found 2;
an independent seed 3901 also found 2, never 1), n=40 seeds 40 and
4001 (best 5 in both). The search is only a witness finder; the
claim rests entirely on the explicit graphs.

Caution recorded for reproducibility: an early version of the delta
count subtracted a spurious term and reported false low counts;
it was caught by brute-force recount and fixed before any witness
in this package was produced. All witnesses here were recounted
independently (below).

## Verification

- `verify.py` — brute force over all 4-subsets and their 3 cyclic
  orderings; checks simplicity, edge count = ex(n; C4) + 1, and the
  exact C4 count; includes negative controls (wrong claimed count,
  removed edge, duplicate edge, swapped edge) that must be rejected.
- `verify2.py` — independent second implementation: codegree
  identity #C4 = ½ Σ C(codeg(u,v), 2) with bitsets, cross-checked
  against the trace(A⁴) identity.
- `run.sh` runs both verifiers. `SHA256SUMS` covers all files.

Trust boundary: the values ex(39; C4) = 122 and ex(40; C4) = 127
are taken from OEIS A006855 (a(39), a(40); a(40) from Brendan
McKay via Max Alekseyev, 2023) and are not reproved here. Everything
else is checked from the explicit edge lists.

## Authorship and disclosure

Signed: David Balsa <davidbp87@gmail.com>. Consent: yes.
This package was produced by Muse (Meta) Spark 1.3, an AI system,
under David Balsa's authorization; David did not personally check
the mathematics. It has not undergone human peer review.
