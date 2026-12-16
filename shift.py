"""Move one printed site to each adjacent available cell, then re-solve.
Independent bit-mask flood fill for every patch with up to the first feasible size (at most four cells).
Run python3 -B shift.py with Node on PATH. No network. OpenAI Codex assisted.
"""
from itertools import combinations
from pathlib import Path

import re,json,subprocess
root=Path(__file__).resolve().parent
grid=''.join(json.loads(re.search(r'const demo=(\[.*?\])',(root/'index.html').read_text())[1].replace("'",'"')))
printed={i for i,c in enumerate(grid) if c=='#'}
blank={i for i,c in enumerate(grid) if c=='.'}
def near(i,j):return abs(i//12-j//12)+abs(i%12-j%12)==1
edges=[(i,j) for i,j in combinations(range(72),2) if near(i,j)]
moves=[(i,j) for i in sorted(printed) for j in sorted(blank) if near(i,j)]
def bits(s):return sum(1<<i for i in s)
left=bits(range(0,72,12));right=left<<11
def spans(layer):
    seen=layer&left
    while not seen&right:
        step=((seen&~right)<<1)|((seen&~left)>>1)|(seen<<12)|(seen>>12)
        new=step&layer&~seen
        if not new:return False
        seen|=new
    return True
def test(a,b,default):
    base=printed-{a}|{b}
    free=sorted(blank-{b}|{a})
    assert len(base)==34 and len(free)==35
    def failed(patch):
        ink=bits(base|set(patch))
        return [edge for edge in edges if not spans(ink&~bits(edge))]
    assert len(edges)==126 and set(default)<=set(free)
    # Try weak sites first to reject invalid candidates sooner.
    order=sorted(base,key=lambda i:spans(bits(base-{i})))
    for size in range(5):
        candidates=[]
        for patch in combinations(free,size):
            layer=bits(base|set(patch))
            if all(spans(layer&~(1<<i)) for i in order+list(patch)):
                candidates.append((len(failed(patch)),patch))
        if candidates:
            assert size==len(default)
            best,patch=min(candidates)
            return dict(move=[a,b],cost=size,solver=default,fail=failed(default),best=patch,remaining=failed(patch),choices=len(candidates))
    raise AssertionError("No repair within four sites")
if __name__=='__main__':
    grids=[]
    for i,j in moves:
        chars=list(grid);chars[i]='.';chars[j]='#'
        grids.append([''.join(chars[k:k+12]) for k in range(0,72,12)])
    js="const net=require('./flow.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(g=>net(g).added)))"
    plans=json.loads(subprocess.check_output(['node','-e',js],cwd=root,input=json.dumps(grids).encode()))
    assert len(plans)==len(moves)
    print(json.dumps([test(i,j,p) for (i,j),p in zip(moves,plans)]))
