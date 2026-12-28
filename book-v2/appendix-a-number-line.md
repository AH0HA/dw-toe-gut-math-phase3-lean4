# Appendix A: The Number-Line Explorations (v2 — formerly Part XIII / Chapter 38)

*Status header, read first: this appendix is the book's play-space —
exploratory analogies between the framework's vocabulary and number
theory. Nothing here is load-bearing; the central mathematics lives in
Chapter 29. It is preserved because two of its four explorations
accidentally brushed against real theorems, and that story is worth
telling honestly.*

## A.1 Prime endings and the coherence rule (formerly 38.2)

v1 observed that consecutive primes "suppress identical-phase
repetition" — consecutive primes avoid repeating their last digits.
Here is the delightful truth: **this is a real discovery of mainstream
number theory.** Lemke Oliver and Soundararajan (2016) showed that
consecutive primes avoid repeating final digits far more than chance
predicts — a genuine bias that startled the field. The framework's
"coherence rule" language is an [I] reading of a published [M]
phenomenon. This appendix now cites the discovery and keeps the
reading — along with v1's reported audit outputs, preserved in
`book-v1-archive/`. Provenance stated plainly: the original Colab
notebooks were never committed to the project record — only their
captions and outputs survive — so a fresh committed script re-deriving
this table is Appendix A's open task under the gatekeeper standard:

| Transition | Audited probability | v1 reading |
|---|---|---|
| 1→1 | 18.998% | repelled — avoids redundant phase re-entry |
| 3→3 | 18.446% | repelled |
| 7→7 | 18.441% | repelled |
| 9→9 | 18.997% | repelled |
| 9→1 | 31.312% | the "golden bridge" — dominant decade-boundary leap |

Identical-ending returns sit consistently below the naive 25%, and the
9→1 transition dominates — the audit's numbers are real; the mainstream
explanation runs through the Hardy–Littlewood k-tuple heuristics rather
than through φ, and the appendix holds both readings side by side, one
[M], one [I].

## A.2 Twin primes as still-points (formerly 38.3)

A gap of 2 read as a phase-conjugate pair around a still point [I].
Pure analogy, kept as such, with v1's audit numbers preserved: 440,311
twin pairs surveyed; the three permitted ending-orbits (1–3, 7–9, 9–1)
occupied with near-perfect balance (33.35% / 33.37% / 33.28%). The
balance is real and expected under standard heuristics; the still-point
reading is the framework's [I]. (The twin prime conjecture itself
remains one of mathematics' great open problems — good company for a
book of labeled conjectures.)

## A.3 Riemann zero gaps (formerly 38.4)

v1 read the zero-gap distribution as a "φ-tuned ground-state rhythm with
δ-jitter." The honest upgrade: the actual statistics of Riemann zero
gaps are one of the most celebrated stories adjacent to physics — they
match **random matrix theory (GUE)**, the same statistics as heavy-atom
energy levels: proved by Montgomery for restricted correlations,
assuming the Riemann hypothesis; verified to astonishing precision in
Odlyzko's computations; and conjectured in full. A computer-checked
proof of the Riemann hypothesis was announced in November 2026 and, as
of December 2026, had not yet appeared in a journal. If it stands,
Montgomery's restricted result no longer needs its assumption. The full
GUE law, the twin prime and Goldbach conjectures, and any φ-pattern in
the zeros would all remain unproven. (Replacing the φ-myth with an overstated GUE-myth
would miss the whole point of this appendix.) There is real, deep resonance
between the zeros and physical spectra; it runs through GUE, not through
φ. The appendix now tells the true story, which is better than the
invented one, and files the φ-reading under [I, unsupported].

## A.4 Goldbach partitions as node capacity (formerly 38.5)

Each even number's count of prime-pair representations read as "how much
structured charge a node can hold" [I]. The Goldbach comet is a real and
beautiful object; the charge reading is analogy, kept as such.

## A.5 The social fractal (formerly 38.6)

Redundancy→groupthink, leakage→institutional breach, etc. — vocabulary
mapping [I], carried over with Part VIII's caveats.

## A.6 What replaced the proof plan (formerly 38.8)

v1's §38.8 restated the eight-factor conjecture as a proof plan. That
conjecture is dead (Chapter 29, Theorem 0), and the living plan — C1
and Q1 (both now settled) and C2 over the icosian ring, with the Lean 4
formalization track — is
maintained in the repository (`re-work-axiom-07162026/CENTRAL_EQUATION.md`),
where a plan belongs: next to its code, under version control, where it
can be audited.

**What This Lets Us Build.** Two kids' activities fall straight out of
A.1 and A.4: the *last-digit prime detective* game (tally consecutive
prime endings, discover the avoidance yourself — a real 2016 discovery
discoverable by a ten-year-old with a hundred-chart) and the *Goldbach
comet plotter* (a one-page Python script; the comet emerges like a
constellation).
