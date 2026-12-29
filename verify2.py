#!/usr/bin/env python3
"""Adversarial second implementation: codegree identity + matrix trace.

#C4 = (1/2) * sum_{u<v} C(codeg(u,v), 2), computed with integer
bitsets; cross-checked against trace(A^4) via
trace(A^4) = 2*sum(deg^2) - 2*|E| + 8*#C4  (standard identity,
verified here on the witnesses themselves against the codegree count).
No code shared with verify.py's 4-set enumeration.
"""
import json

EX = {39: 122, 40: 127}

def count_c4_codegree(n, edges):
    adj = [0] * n
    for i, j in edges:
        adj[i] |= 1 << j; adj[j] |= 1 << i
    total = 0
    for u in range(n):
        for v in range(u + 1, n):
            c = bin(adj[u] & adj[v]).count("1")
            total += c * (c - 1) // 2
    assert total % 2 == 0
    return total // 2, adj

def count_c4_trace(n, edges, adj):
    # A^2 entries via bitsets weighted by codegrees; trace(A^4)=sum_{u,v}(A^2)_{uv}^2
    a2 = [[0] * n for _ in range(n)]
    for u in range(n):
        a2[u][u] = bin(adj[u]).count("1")
        for v in range(u + 1, n):
            a2[u][v] = a2[v][u] = bin(adj[u] & adj[v]).count("1")
    tr4 = sum(a2[u][v] ** 2 for u in range(n) for v in range(n))
    deg = [bin(adj[u]).count("1") for u in range(n)]
    num = tr4 - 2 * sum(d * d for d in deg) + 2 * len(edges)
    assert num % 8 == 0, num
    return num // 8

def main():
    data = json.load(open("witnesses.json"))
    for w in data["witnesses"]:
        edges = [tuple(e) for e in w["edges"]]
        assert len(edges) == EX[w["n"]] + 1 == w["edges_count"]
        c1, adj = count_c4_codegree(w["n"], edges)
        c2 = count_c4_trace(w["n"], edges, adj)
        print(f"n={w['n']} codegree C4={c1} trace C4={c2} claimed={w['c4_count']}")
        assert c1 == c2 == w["c4_count"]
    print("SECOND IMPLEMENTATION OK")

if __name__ == "__main__":
    main()
