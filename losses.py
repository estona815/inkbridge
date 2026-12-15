"""Reproduce all minimum straight-cut repairs, then test shared pairs.
Run python3 losses.py in the extracted directory. Generated with OpenAI Codex.
"""
from functools import lru_cache
from itertools import combinations
from sample import ink, spans
import area

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    # Extend the 108 axis-aligned masks in area.py with both diagonals.
    diagonals = [(i, i+s, i+2*s) for i in range(48) for s in (11,13)
                 if 0 <= i%12 + 2*(s-12) < 12]
    area.masks.extend(map(area.bits, diagonals))
    area.frontier.cache_clear()
    assert len(set(area.masks)) == len(area.masks) == 188
    answers = set()

    @lru_cache(None)
    def search(printed, budget):
        # On a failed cut, a new crossing must use a first new site.
        # Branch over ALL possible first sites bordering the reachable
        # region or the left contact. No prior repair is required.
        gate = area.frontier(printed)
        if gate is None:
            answers.add(tuple(area.sites(printed & ~area.bits(ink))))
        elif budget:
            for site in area.sites(gate):
                search(printed | (1 << site), budget-1)

    search(area.bits(ink), 6)
    assert len(answers) == 3 and all(len(a)==6 for a in answers)
    common = set.intersection(*(ink.union(a) for a in answers))
    hits = list(combinations(sorted(common),2))
    assert len(hits)==703
    for add in sorted(answers):
        layout = ink.union(add)
        assert all(spans(layout.difference(area.sites(mask))) for mask in area.masks)
        failures = [hit for hit in hits if not spans(layout.difference(hit))]
        print(add, len(failures), 'failures in', len(hits), 'pairs')
