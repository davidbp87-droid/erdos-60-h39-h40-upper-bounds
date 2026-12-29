# Novelty search — Erdős #60, h(39) ≤ 2, h(40) ≤ 5

Searches performed 2026-12-29 (Europe/Madrid), before computing and
repeated in substance before publishing. A negative search is not a
proof of priority; gaps are noted.

## OEIS
- A006855 (ex(n; C4)): full entry read via the oeis/oeisdata export
  (seq/A006/A006855.seq, revision #93, 2026-12-15), including Links:
  values through a(40) = 127; a(39) = 122; a(40) from Brendan McKay
  communicated by Max Alekseyev (2023). No h(n) values in the entry.
  The b-file was not separately retrieved (oeisdata holds only
  metadata for supporting files); the sequence terms in the entry
  itself cover n ≤ 40, which is all that is used here.
- A335820 (number of extremal C4-free graphs): read via oeisdata;
  terms only through n = 37 (a(22)–a(37) from Brendan McKay, 2022).
  No extremal census at n = 39, 40, consistent with no published
  h(39)/h(40) lower-bound argument via census.

## EPAD (Erdős Problem a Day) / teorth
- EPAD submission 42bexr (VERIFIED 2026-12-23): exact h(n) or short
  ranges for 19 ≤ n ≤ 38 only; ranges 2–3 at n = 20, 21, 23, 28, 29,
  34, 35 and 2–4 at n = 30, 31 explicitly left open ("We did not try
  to close the ranges"). Nothing at n = 39, 40.
- EPAD working report on #60 (2026-07-27): h(n) = 2 for 14 ≤ n ≤ 18.
- teorth/erdosproblems data (problems.yaml, read 2026-12-29):
  #60 status "open (Lean)", prize "no", OEIS A006855; Lean disproof
  note (miraleung/formal-conjectures-proofs, Palomar 2026-12-09).
  The erdosproblems.com forum was not read (site excludes AI agents).

## Zenodo / DataCite (December 2026 claims)
- Zenodo 24726647 (2026-12-01): d-regular graphs, ≥ d^{3/2}/100
  four-cycles; explicitly does not address the one-extra-edge case.
- Zenodo 24765871 (2026-12-03): quadratic lower bound for a regular
  family; no small-n h(n) table.
- Web searches for "h(39)"/"h(40)" with four-cycles/ex(n,C4), and
  DataCite for "Erdős Problem 60": no record of h(39) or h(40)
  values found. Gap: DataCite was searched via web search, not its
  API; unindexed or very recent deposits could be missed.

## Own repositories
- `gh repo list davidbp87-droid` (533+ repos, 2026-12-29): no
  existing erdos-60 repository (only erdos-600/604/608).

## Prior literature
- Qiao–Zhan, arXiv:2001.11723: h(n) = 1 for 6 ≤ n ≤ 11,
  h(12) = h(13) = 2, h(22) = 1.
- Howe–Huffman–Kohlmeyer–Kruer, Hexagon 2611.00751 (2026-11):
  asymptotic disproof h(n_j) = o(√n_j); no small-n table at 39/40.
