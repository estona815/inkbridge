"""Exhaustive certificate for the default 12 by 6 example, independent of flow.js."""
from itertools import combinations
from pathlib import Path
import re,json
raw=Path(__file__).with_name('index.html').read_text()
rows=json.loads(re.search(r'const demo=(\[.*?\])',raw)[1].replace("'",'"'))
w=len(rows[0]);h=len(rows)
ink={i for i,c in enumerate(''.join(rows)) if c=='#'}
free=[i for i,c in enumerate(''.join(rows)) if c=='.']
def spans(p):
    todo=[x for x in p if x%w==0]
    seen=set(todo)
    while todo:
        i=todo.pop()
        if i%w==w-1:return True
        for j in (i-1,i+1,i-w,i+w):
            if j in p and j not in seen and abs(j%w-i%w)+abs(j//w-i//w)==1:
                seen.add(j);todo.append(j)
    return False
def survives(p):return spans(p) and all(spans(p-{x}) for x in p)
assert sum(not spans(ink-{x}) for x in ink)==16
for k in range(4):
    candidates=list(combinations(free,k))
    valid=[q for q in candidates if survives(ink.union(q))]
    print(k,len(candidates),len(valid))
    assert bool(valid)==(k==3)
assert (41,42,45) in valid
