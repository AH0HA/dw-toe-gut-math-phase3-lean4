#!/usr/bin/env python3
"""Exact check of the answer to Question Q1 in CENTRAL_EQUATION.md.

Claim: the two-variable icosian theta is a finite sum of products of four
rank-1 thetas over Z[phi]:

    Theta = t0^4 + t1^4 + t2^4 + t3^4 + 12 * t0*t1*t2*t3

where, for c in {0, 1/2, phi/2, phi^2/2},

    t_c(tau1, tau2) = sum over y in c + Z[phi] of
                      exp(2 pi i (y^2 tau1 + sigma(y)^2 tau2)).

Pure stdlib, integer arithmetic. Numbers a + b*phi are pairs (a, b);
icosians and the y above are stored doubled, so norms are stored times 4.
"""
from collections import Counter
from itertools import product
from math import isqrt

SHELLS = 5  # compare all norms N = a + b*phi with a + b <= SHELLS
H = 4 * SHELLS


def mul(u, v):
    (a, b), (c, d) = u, v
    return (a * c + b * d, a * d + b * c + b * d)


def add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def unit_icosians():
    units = set()
    for i in range(4):
        for s in (2, -2):
            q = [(0, 0)] * 4
            q[i] = (s, 0)
            units.add(tuple(q))
    for s in product((1, -1), repeat=4):
        units.add(tuple((t, 0) for t in s))
    even = [p for p in product(range(4), repeat=4) if len(set(p)) == 4
            and sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2 == 0]
    for p in even:
        for s in product((1, -1), repeat=3):
            v = [(0, 0), (s[0], 0), (0, s[1]), (-s[2], s[2])]
            q = [None] * 4
            for k in range(4):
                q[p[k]] = v[k]
            units.add(tuple(q))
    return units


mod2 = lambda c: (c[0] % 2, c[1] % 2)
units = unit_icosians()
gens = {tuple(mod2(c) for c in q) for q in units}
gens |= {tuple(mod2(mul((0, 1), c)) for c in q) for q in units}

# Residues of (doubled) icosians mod 2 = cosets of L = Z[phi]<1,i,j,k> in the icosians.
code, frontier = {((0, 0),) * 4}, [((0, 0),) * 4]
while frontier:
    w = frontier.pop()
    for g in gens:
        n = tuple(mod2(add(a, b)) for a, b in zip(w, g))
        if n not in code:
            code.add(n)
            frontier.append(n)
print(f"unit icosians: {len(units)}   cosets of the diagonal sublattice: {len(code)}")

NAME = {(0, 0): "t0", (1, 0): "t1", (0, 1): "t2", (1, 1): "t3"}  # 0, 1/2, phi/2, phi^2/2
types = Counter("*".join(sorted(NAME[c] for c in w)) for w in code)
print("coset types:", dict(sorted(types.items())))
five_terms = types == Counter({"t0*t0*t0*t0": 1, "t1*t1*t1*t1": 1, "t2*t2*t2*t2": 1,
                               "t3*t3*t3*t3": 1, "t0*t1*t2*t3": 12})
print("exactly t0^4 + t1^4 + t2^4 + t3^4 + 12*t0*t1*t2*t3:", five_terms)


def rank1(c):
    """Squares y^2 (times 4) for doubled y = a + b*phi in c + 2Z[phi].

    y^2 = (a^2 + b^2) + (2ab + b^2) phi, and the twisted trace is
    a^2 + 2ab + 2b^2 = (a + b)^2 + b^2, so |b| and |a + b| are bounded.
    """
    t, r = Counter(), isqrt(H)
    for b in range(-r, r + 1):
        for s in range(-r, r + 1):
            a = s - b
            if s * s + b * b <= H and mod2((a, b)) == c:
                t[mul((a, b), (a, b))] += 1
    return t


T = {c: rank1(c) for c in NAME}


def times(x, y):
    r = Counter()
    for u, m in x.items():
        for v, n in y.items():
            w = add(u, v)
            if w[0] + w[1] <= H:
                r[w] += m * n
    return r


# Right side: the five-term formula.
t0, t1, t2, t3 = (T[c] for c in ((0, 0), (1, 0), (0, 1), (1, 1)))
right = Counter()
for t in (t0, t1, t2, t3):
    right.update(times(times(t, t), times(t, t)))
for k, n in times(times(t0, t1), times(t2, t3)).items():
    right[k] += 12 * n

# Left side: icosians listed one at a time. x is an icosian exactly when its
# doubled residue lies in the code (independent of the products above).
left, r = Counter(), isqrt(H)
pts = [((s - b, b), mul((s - b, b), (s - b, b))) for b in range(-r, r + 1)
       for s in range(-r, r + 1) if s * s + b * b <= H]
size = lambda q: q[0] + q[1]
for y1, n1 in pts:
    for y2, n2 in pts:
        n12 = add(n1, n2)
        if size(n12) > H:
            continue
        for y3, n3 in pts:
            n123 = add(n12, n3)
            if size(n123) > H:
                continue
            for y4, n4 in pts:
                n = add(n123, n4)
                if size(n) <= H and (mod2(y1), mod2(y2), mod2(y3), mod2(y4)) in code:
                    left[n] += 1

print(f"\ntwo-variable coefficients compared: {len(left)}   icosians counted: {sum(left.values())}")
print("Q1 identity:", "PASS" if left == right else "FAIL")

line = Counter()
for (a, b), n in right.items():
    line[(a + b) // 4] += n
E4 = {0: 1, **{n: 240 * sum(d**3 for d in range(1, n + 1) if n % d == 0) for n in range(1, SHELLS + 1)}}
print("on the golden line (Claim C1):", dict(sorted(line.items())))
print("equals E4:", "PASS" if dict(line) == E4 else "FAIL")
