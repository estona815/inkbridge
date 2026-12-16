"""Does omitting one original printed site change the preferred three-cell patch?
Compare B and the nominal two-scratch leader, without moving any patch.
Keep the original scratch locations, including hits on already blank sites.
OpenAI Codex assisted with code and analysis. Python 3.9+, standard library.
"""
from pathlib import Path
import itertools,json,re
raw=Path(__file__).with_name('index.html').read_text()
rows=json.loads(re.search(r'const demo=(\[.*?\])',raw)[1].replace("'",'"'))
assert len(rows)==6 and all(len(r)==12 for r in rows)
original={i for i,c in enumerate(''.join(rows)) if c=='#'}
patches=[{52,53,55},{41,53,55}]
assert len(original)==34 and all(not original&p for p in patches)
def bits(s):return sum(1<<i for i in s)
left=bits(range(0,72,12))
right=left<<11
def expand(x):
    return ((x&~right)<<1)|((x&~left)>>1)|(x<<12)|(x>>12)
def fails(layer):
    reach=layer&left
    while not reach&right:
        more=expand(reach)&layer&~reach
        if not more:return 1
        reach|=more
    return 0
single=[(1<<i)|(1<<j) for i in range(72) for j in (i+1,i+12)
        if j<72 and expand(1<<i)&(1<<j)]
double=[x|y for x,y in itertools.combinations(single,2) if not (x|expand(x))&y]
assert len(set(single))==len(single)==126 and len(set(double))==len(double)==6783
def score(skip,patch):
    layer=bits((original-{skip})|patch)
    assert not fails(layer)
    return [sum(fails(layer&~cut) for cut in seq) for seq in (single,double)]
data=[dict(site=i,B=score(i,patches[0]),alt=score(i,patches[1])) for i in [None]+sorted(original)]
assert data[0]==dict(site=None,B=[0,1007],alt=[1,792])
if __name__=='__main__':print(json.dumps(data))
