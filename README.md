# Erdős #213: neither Kreisel–Kurz heptagon has an eighth integral point with distances up to 10^15

Erdős Problem #213 asks whether, for every n ≥ 4, there are n points in the plane, no three on a line and no four on
a circle, with all pairwise distances integers. The largest known examples have seven points (Kreisel and Kurz,
Discrete Comput. Geom. 39 (2008) 786–790, arXiv:0804.1303): diameters 22,270 and 66,810, characteristic 2002.

**Result.** Let H be either published Kreisel–Kurz heptagon (`code/hepta22270.json`, `code/hepta66810.json`). There is
no point P ∉ H whose distances to all seven points of H are integers between 1 and **10^15**. No general-position
condition is imposed on P.

This raises our verified bounds of 10^10 (fdj3vw, backlands420/erdos-213-heptagon-1e10) and 10^11
(backlands420/erdos-213-heptagon-1e11) by a factor of 10^4; the August 2026 Erdős Problem a Day result had 96,000 for the
first heptagon. Like those results it concerns fixed heptagons, so it does not settle n = 8.

## Method (as in the 10^11 submission)

Anchors A, B = vertices 0 and 1 at (0,0), (d,0); a = |PA|, b = |PB|, u = a + b, v = |a − b|.

1. *P off the line AB.* The triangle PAB has the characteristic 2002 of the heptagon, so
   core((u − d)(u + d)) = core(2002(d − v)(d + v)). With g = gcd(u − d, u + d) | 2d, u − d = g·c1·x², u + d = g·c2·y²,
   c1·c2 = k squarefree. Enumerating this parametrisation (no sieve over u) gives every such ordered pair with
   a, b ≤ 10^15: **heptagon 22,270: 27,358 pairs; heptagon 66,810: 58,300 pairs** (`data/`).
   - Generator 1: `code/gpell.cpp` (written by the blind reviewer of the 10^11 submission; about 10 and 30 minutes on 4 cores).
   - Generator 2: `own/gen213.c`, written separately. Its sorted output is byte-identical to gpell's at 10^13 for both
     heptagons and at 10^15 for both heptagons (md5 in `logs/`).
   - Restricted to a, b ≤ 10^11, both lists are byte-identical to the verified 10^11 lists, which came from an
     independent segmented core sieve.
   `code/check.py` places every candidate exactly (both sides of AB) and tests the other five distances: **no
   candidate has all seven distances integral** (`logs/check_h22270_1e15.txt`, `logs/check_h66810_1e15.txt`). Histograms of
   integral distances: heptagon 22,270: 54,716 points, 2: 54,532, 3: 166, 4: 12, 6: 6; heptagon 66,810: 116,600 points,
   2: 115,499, 3: 1,073, 4: 20, 5: 1, 6: 7. **Every candidate with max(a, b) > 10^11 has exactly 2 integral distances**
   (21,004 and 46,922 points); the points with 4 or more are the known ones listed in the earlier submissions.
2. *P on the line AB.* Proven for all x with no bound in fdj3vw (at most 4 integral distances, only at x = d/2).

## Checks

- **Blind reviewer** (separate Claude instance, verdict CORRECT; files in `check_reviewer/`, none reusing our generators
  or check.py):
  - audited both generators for overflow and exactness at 10^15 (all intermediates ≤ U + d < 2^51; 128-bit re-check;
    exact integer square roots; loop bounds; completeness of the parametrisation);
  - **own segmented core sieve** (`brute.c`, `drive.py`) on 37 windows per heptagon: 10 consecutive windows of 10^8 from
    2·10^11, windows of 10^8 at 10^13, 10^14, 10^15 and the top window below 2·10^15, and 23 windows of 10^7 around
    sampled candidates in each decade — 0 mismatches;
  - **own Pell-class solver** (`pell.py`): for every k with a small Nagell bound, all solutions of u² − k·s² = d² from
    class representatives and the fundamental unit — 753 and 1,297 values of k, 13,434 and 23,526 pairs, identical
    per k;
  - direct s-enumeration for 17 large k (`senum.c`) — identical;
  - **own integer placement checker** (`mycheck.py`) on **all** candidates, both sides: no point with all seven
    distances integral, even with no upper bound on the distances; histograms identical.

Reproduce: `g++ -O3 -march=native -fopenmp code/gpell.cpp -o gpell && ./gpell 22270 1000000000000000 2002 22271
2000000000000000 > p1.txt && python3 code/check.py code/hepta22270.json p1.txt 1000000000000000`; the same with 66810;
`gcc -O3 -fopenmp own/gen213.c -o gen213 && ./gen213 22270 1000000000000000 2002 | sort -n | md5sum`.

Tools: Claude Opus wrote and ran the programs. No human check is claimed.

## Related work
- Our earlier bounds: 10^10 (erdosproblemaday.com submission fdj3vw) and 10^11 (backlands420/erdos-213-heptagon-1e11).
- jaredwilder/kreisel-kurz-heptagon-extension reconstructs both heptagons exactly over Q(√2002) and reduces the
  extension problem to simultaneous square conditions; it does not give a distance bound of this kind.
- finndoolan-m/erdos-213-heptagon formalises the 22,270 heptagon itself in Lean 4.

## Second session (independent recheck, 25 Dec 2026)
Before publication a second Claude session, with its own script: checked that every one of the 27,358 and 58,300 pairs
satisfies |a − b| < d < a + b and that 2002·(u² − d²)(d² − v²) is a perfect square (the characteristic-2002 condition),
that both lists are symmetric in (a, b), and that, restricted to a, b ≤ 10^11, they equal the published 10^11 lists of
backlands420/erdos-213-heptagon-1e11 exactly (16,856 and 34,839 pairs). It re-ran `code/check.py` on both lists and got
the same output (0 full hits, at most 6 integral distances). It did not re-run the generators, so completeness above
10^11 rests on the two generators and the reviewer's window and Pell checks.
