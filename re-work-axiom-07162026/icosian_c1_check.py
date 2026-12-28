#!/usr/bin/env python3
"""Exact check of Claim C1 in CENTRAL_EQUATION.md. Pure stdlib, no floating point.

Numbers a + b*phi of Z[phi] are integer pairs (a, b), with phi^2 = phi + 1.
An icosian x is stored as 2x: four Z[phi] coordinates.

For N(x) = a + b*phi:
    N + sigma(N)                  = 2a + b     plain trace   (tau1 = tau2 = tau)
    (phi*N - sigma(phi*N))/sqrt5  = a + b      twisted trace (tau1 = (phi/sqrt5) tau,
                                                              tau2 = (phi^-1/sqrt5) tau)
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import isqrt

SHELLS = 5  # E8 shells |v|^2 = 2, 4, ..., 2*SHELLS


def mul(u, v):
    (a, b), (c, d) = u, v
    return (a * c + b * d, a * d + b * c + b * d)


def norm(q):
    s = [mul(c, c) for c in q]
    a, b = sum(t[0] for t in s), sum(t[1] for t in s)
    assert a % 4 == 0 and b % 4 == 0
    return (a // 4, b // 4)


def unit_icosians():
    units = set()
    for i in range(4):
        for s in (2, -2):
            q = [(0, 0)] * 4
            q[i] = (s, 0)
            units.add(tuple(q))
    for s in product((1, -1), repeat=4):
        units.add(tuple((t, 0) for t in s))
    for p in permutations(range(4)):
        if sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2:
            continue  # even permutations only
        for s in product((1, -1), repeat=3):
            v = [(0, 0), (s[0], 0), (0, s[1]), (-s[2], s[2])]  # 0, 1, phi, 1/phi
            q = [None] * 4
            for k in range(4):
                q[p[k]] = v[k]
            units.add(tuple(q))
    return units


def z_basis(rows):
    """Integer row reduction to a Z-basis."""
    rows, r = [list(x) for x in rows], 0
    for c in range(8):
        while True:
            live = [i for i in range(r, len(rows)) if rows[i][c]]
            if not live:
                break
            p = min(live, key=lambda i: abs(rows[i][c]))
            rows[r], rows[p] = rows[p], rows[r]
            for i in range(r + 1, len(rows)):
                k = rows[i][c] // rows[r][c]
                if k:
                    rows[i] = [x - k * y for x, y in zip(rows[i], rows[r])]
            if not any(rows[i][c] for i in range(r + 1, len(rows))):
                r += 1
                break
        rows = [x for x in rows if any(x)]
    return rows


def unflat(f):
    return [(f[2 * i], f[2 * i + 1]) for i in range(4)]


def decompose(G):
    """G = sum d_i (x_i + sum_{j>i} u_ij x_j)^2, exactly."""
    q = [[F(x) for x in row] for row in G]
    n = len(q)
    for i in range(n):
        for j in range(i + 1, n):
            q[j][i] = q[i][j]
            q[i][j] /= q[i][i]
        for k in range(i + 1, n):
            for l in range(k, n):
                q[k][l] -= q[k][i] * q[i][l]
    return q


def short_vectors(G, bound):
    q, n = decompose(G), len(G)

    def fits(t, c, r):
        return (t + c) ** 2 <= r

    def rec(i, x, left):
        if i < 0:
            yield tuple(x)
            return
        c = sum((q[i][j] * x[j] for j in range(i + 1, n)), F(0))
        r = left / q[i][i]
        reach = isqrt(r.numerator // r.denominator) + 1
        mid = -(c.numerator // c.denominator)
        for t in range(mid - reach - 1, mid + reach + 2):
            if fits(t, c, r):
                x[i] = t
                yield from rec(i - 1, x, left - q[i][i] * (t + c) ** 2)
        x[i] = 0

    yield from rec(n - 1, [0] * n, F(bound))


def sigma(k, n):
    return sum(d**k for d in range(1, n + 1) if n % d == 0)


def ideal_sigma1(nu):
    """Sum of N(d) over ideals d dividing nu in Z[phi]."""
    a, b = nu
    m, p, res = a * a + a * b - b * b, 2, 1
    while m > 1:
        k = 0
        while m % p == 0:
            m //= p
            k += 1
        if k and p == 5:
            res *= sum(5**i for i in range(k + 1))
        elif k and p % 5 in (2, 3):
            res *= sum(p ** (2 * i) for i in range(k // 2 + 1))
        elif k:
            e, y = 0, nu
            while y[0] % p == 0 and y[1] % p == 0:
                y, e = (y[0] // p, y[1] // p), e + 1
            res *= sum(p**i for i in range(e + 1)) * sum(p**i for i in range(k - e + 1))
        p += 1
    return res


units = unit_icosians()
assert all(norm(q) == (1, 0) for q in units)
phi_units = [[mul((0, 1), c) for c in q] for q in units]
B = z_basis([[z for c in q for z in c] for q in list(units) + phi_units])
print(f"unit icosians: {len(units)}   Z-rank of the icosian ring: {len(B)}")


def twisted(n):
    return n[0] + n[1]


def half_gram(f):
    val = lambda v: f(norm(unflat(v)))
    return [[F(val([x + y for x, y in zip(u, v)]) - val(u) - val(v)) for v in B] for u in B]


print("\n--- Is the twisted form E8? ---")
G = half_gram(twisted)  # bilinear form with (x,x) = 2(a+b)
d = decompose([[g for g in row] for row in G])
det = 1
for i in range(8):
    det *= d[i][i]
integral = all(g.denominator == 1 for row in G for g in row)
even = all(G[i][i] % 2 == 0 for i in range(8))
posdef = all(d[i][i] > 0 for i in range(8))
print(f"integral: {integral}   even: {even}   positive definite: {posdef}   det: {det}")
is_e8 = integral and even and posdef and det == 1
print(f"even unimodular of rank 8, hence isometric to E8 (uniqueness): {is_e8}")

print("\n--- Coefficients ---")
tw, plain, norms = Counter(), Counter(), Counter()
for v in short_vectors(G, 2 * SHELLS):
    w = [sum(v[i] * B[i][k] for i in range(8)) for k in range(8)]
    n = norm(unflat(w))
    norms[n] += 1
    tw[twisted(n)] += 1
E4 = {0: 1, **{n: 240 * sigma(3, n) for n in range(1, SHELLS + 1)}}
print("twisted theta:", dict(sorted(tw.items())))
print("E4           :", E4)
print("C1 corrected, tau1=(phi/sqrt5)tau, tau2=(phi^-1/sqrt5)tau:", "PASS" if dict(tw) == E4 else "FAIL")



def plain_trace(n):
    return 2 * n[0] + n[1]


for v in short_vectors(half_gram(plain_trace), 2 * SHELLS):  # (x,x) = 2*(2a+b)
    w = [sum(v[i] * B[i][k] for i in range(8)) for k in range(8)]
    plain[plain_trace(norm(unflat(w)))] += 1
print("plain-diagonal theta:", dict(sorted(plain.items())))
print("C1 as first printed, tau1=tau2=tau:", "PASS" if dict(plain) == E4 else "FAIL (not E4)")

print("\n--- Side check for C2 (finite evidence, not a proof) ---")
bad = [n for n, c in norms.items() if n != (0, 0) and c != 120 * ideal_sigma1(n)]
print(f"norms tested: {len(norms) - 1}   icosians of norm nu = 120*sigma_1(nu): "
      f"{'all match' if not bad else bad}")
