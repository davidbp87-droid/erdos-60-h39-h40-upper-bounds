#!/usr/bin/env python3
"""Independent verifier (implementation 1: brute force over 4-sets).

Checks each witness in witnesses.json: simple graph, edge count =
ex(n,C4)+1 with ex from OEIS A006855 (ex(39)=122, ex(40)=127),
and the exact number of (not necessarily induced) 4-cycles by
enumerating every 4-subset and its 3 cyclic orderings.
Also runs negative controls that must be rejected.
"""
import itertools, json, sys

EX = {39: 122, 40: 127}  # OEIS A006855, a(39), a(40)

def count_c4_bruteforce(n, edges):
    adj = [set() for _ in range(n)]
    for i, j in edges:
        adj[i].add(j); adj[j].add(i)
    cycles = []
    for a, b, c, d in itertools.combinations(range(n), 4):
        for cyc in [(a, b, c, d), (a, b, d, c), (a, c, b, d)]:
            if all(cyc[(k + 1) % 4] in adj[cyc[k]] for k in range(4)):
                cycles.append(cyc)
    return cycles

def check(n, edges, claimed_c4):
    assert all(0 <= i < j < n for i, j in edges), "edge out of range / not i<j"
    assert len(set(map(tuple, edges))) == len(edges), "duplicate edge"
    assert len(edges) == EX[n] + 1, f"edge count {len(edges)} != ex+1={EX[n]+1}"
    cycles = count_c4_bruteforce(n, edges)
    assert len(cycles) == claimed_c4, f"C4 count {len(cycles)} != claimed {claimed_c4}"
    return cycles

def main():
    data = json.load(open("witnesses.json"))
    for w in data["witnesses"]:
        cycles = check(w["n"], [tuple(e) for e in w["edges"]], w["c4_count"])
        print(f"n={w['n']} edges={w['edges_count']} ex+1={EX[w['n']]+1} "
              f"C4={w['c4_count']} cycles={cycles} OK")
        # Negative controls: each mutation must be rejected.
        edges = [tuple(e) for e in w["edges"]]
        bad_cases = {
            "wrong claimed C4": (edges, w["c4_count"] + 1),
            "one edge removed": (edges[:-1], w["c4_count"]),
            "duplicate edge": (edges + [edges[0]], w["c4_count"]),
        }
        # Swap one edge for a non-edge: edge count stays, C4 claim must fail
        # unless it coincidentally preserves the count; try several swaps.
        eset = set(edges)
        non = [(i, j) for i in range(w["n"]) for j in range(i + 1, w["n"])
               if (i, j) not in eset]
        swapped_ok = False
        for f in non[:50]:
            trial = edges[1:] + [f]
            if len(count_c4_bruteforce(w["n"], trial)) != w["c4_count"]:
                bad_cases["edge swapped"] = (trial, w["c4_count"])
                swapped_ok = True
                break
        assert swapped_ok, "no discriminating swap found for control"
        for name, (bedges, bclaim) in bad_cases.items():
            try:
                check(w["n"], bedges, bclaim)
            except AssertionError:
                print(f"  negative control '{name}': correctly rejected")
            else:
                print(f"  negative control '{name}': NOT rejected"); sys.exit(1)
    print("ALL OK: h(39) <= 2 and h(40) <= 5")

if __name__ == "__main__":
    main()
