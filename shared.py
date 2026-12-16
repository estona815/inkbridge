"""Synthetic damage at fixed unit voltage. Run python3 -B shared.py.
Exact arithmetic via scratch_current.py. OpenAI Codex assisted.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
from json import loads, dumps
from scratch_current import current, films, spans, pairs, w


def edges(nodes):
    return {(a,b) for a,b in pairs if a in nodes and b in nodes}


def rename(site):
    return 55 if site == 66 else site


def check():
    b, alt = films
    assert b - alt == {55} and alt - b == {66}
    assert 55 % w not in [0,w-1] and 66 % w not in [0,w-1]
    mapped = {tuple(sorted(map(rename, edge))) for edge in edges(alt)}
    assert mapped | {(43,55)} == edges(b) and (43,55) not in mapped
    assert {e for e in mapped if 55 in e} == {(54,55),(55,67)}
    shared = b & alt
    cuts = [(a,b) for a,b in combinations(pairs,2)
            if all(abs(i%w-j%w)+abs(i//w-j//w)>1 for i in a for j in b)]
    assert len(cuts)==6783
    result = {}
    for key, cases in [('single',[(p,) for p in pairs]), ('double',cuts)]:
        counts = {k:Counter() for k in ['all','shared','miss55','hit55']}
        for scratches in cases:
            hit = set().union(*scratches)
            x,y = b-hit, alt-hit
            u,v = current(x),current(y)
            assert (u>0)==bool(spans(x)) and (v>0)==bool(spans(y))
            if 55 not in hit:
                assert u>=v
            if 55 in hit and 66 in hit:
                assert u==v
            label = ('both open' if u==v==0 else 'equal' if u==v else
                     'B alone' if not v else 'alternative alone' if not u else
                     'B higher' if u>v else 'alternative higher')
            counts['all'][label]+=1
            counts['hit55' if 55 in hit else 'miss55'][label]+=1
            if hit<=shared:
                counts['shared'][label]+=1
        result[key]=counts
    return result


if __name__=='__main__':
    summary=check()
    print(dumps(summary))
    page=Path(__file__).with_name('shared.html')
    if page.exists():
        assert summary==loads(page.read_text().split('id="counts">')[1].split('</script>')[0])
