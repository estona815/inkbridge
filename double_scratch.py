"""Run python3 double_scratch.py from the extracted InkBridge repository.

Same synthetic film, eight equal-area candidates, all separated scratch pairs.
No probabilities assumed. Co-disconnection counts refer to the named layouts.
"""
from itertools import combinations
from collections import Counter
from pairs import ink, pairs, spans, valid, w

A, B, C = (41, 42, 45), (52, 53, 55), (60, 64, 65, 66)
designs = [A, B, C] + [q for q in valid if q not in (A, B)]
assert len(valid) == 8 and A in valid and B in valid
layers = [ink.union(q) for q in designs]

def separated(a, b):
    return all(abs(i % w - j % w) + abs(i // w - j // w) > 1
               for i in a for j in b)

def failures(*cuts):
    return tuple(int(not spans(layer.difference(*cuts))) for layer in layers)

def direction(pair):
    return 'H' if pair[1] - pair[0] == 1 else 'V'

single = {p: failures(p) for p in pairs}
shared = set.intersection(*layers[:3])
trials = []
for p, q in combinations(pairs, 2):
    if separated(p, q):
        kind = ''.join(sorted((direction(p), direction(q))))
        safe = not any(single[p][:3] + single[q][:3])
        trials.append((kind, set(p + q) <= shared, safe, failures(p, q)))

def totals(rows):
    return [sum(col) for col in zip(*rows)]

print('Added cells | one scratch | two scratches (all, HH, HV, VV)')
groups = [[r[-1] for r in trials if key in ('all', r[0])]
          for key in ('all', 'HH', 'HV', 'VV')]
print('Case counts', len(pairs), *map(len, groups))
scores = [totals(single.values())] + [totals(g) for g in groups]
for q, row in zip(designs, zip(*scores)):
    print(q, *row, '(extra cell)' if q == C else '')
    assert row[1] == sum(row[2:])

print('Browser filters | cases | A B C failures | neither, only A, only B, both A+B')
for common in (False, True):
    for strict in (False, True):
        for key in ('all', 'HH', 'HV', 'VV'):
            rows = [f[:3] for k, shared_hit, safe, f in trials
                    if (not common or shared_hit) and (not strict or safe)
                    and key in ('all', k)]
            counts = Counter(a + 2*b for a, b, _ in rows)
            print('shared' if common else 'any', 'solo-safe' if strict else 'any',
                  key, len(rows), totals(rows), [counts[i] for i in range(4)])
assert len(trials) == 6783 and scores[1][:2] == [945, 1007]
assert failures((30, 31), (36, 37))[:3] == (0, 1, 0)
