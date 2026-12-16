"""Independent exact-fraction audit. Run python3 -B ranges.py in the extracted folder.
Synthetic placements only. Created with OpenAI Codex.
"""
from fractions import Fraction
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    from double_scratch import scores, designs, C, trials, pairs

intervals = [(0, 100), (0, 25), (10, 30), (30, 100)]
rates = {q: (Fraction(a, len(pairs)), Fraction(b, len(trials)))
         for q, a, b in zip(designs, scores[0], scores[1]) if q != C}


def ranking(lo, hi):
    # Evaluate every whole percent as well as the two endpoint comparisons.
    # A pairwise difference is affine so no interior fraction can exceed both ends.
    gaps = {q: {} for q in rates}
    for p in range(lo, hi + 1):
        points = {q: (100-p)*a + p*b for q, (a, b) in rates.items()}
        for q, value in points.items():
            gaps[q][p] = value - min(points.values())
    rows = []
    for q, values in gaps.items():
        worst = max(values.values())
        ends = [f'{p}%' for p in (lo, hi) if values[p] == worst]
        if not ends:
            raise RuntimeError('Check endpoint calculation')
        rows.append((worst, q, ', '.join(ends)))
    return [[', '.join(map(str, q)), f'{float(worst):.4f}', ends]
            for worst, q, ends in sorted(rows)]


if __name__ == '__main__':
    for bounds in intervals:
        print(bounds, ranking(*bounds))
