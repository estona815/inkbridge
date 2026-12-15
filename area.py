"""Find the least added area on the fixed strip. Run beside scratch.py."""
from scratch import ink, plans, triples, w, h
from sample import free,spans
from functools import lru_cache
left=sum(1<<(i*w) for i in range(h))
right=left<<(w-1)
def bits(s):return sum(1<<i for i in s)
def sites(m):return [i for i in range(w*h) if m>>i&1]
def expand(x):
    return left|(x<<w)|(x>>w)|((x&~right)<<1)|((x&~left)>>1)
masks=[bits(t) for t in triples]
@lru_cache(None)
def frontier(p):
    # A disconnected scratch must gain a site bordering its reachable region.
    # Any new crossing uses a first new site, possibly at the left contact.
    best=None
    for hit in masks:
        live=p&~hit
        x=left&live
        while not x&right:
            y=expand(x)
            if y&live==x:
                gate=y&bits(free)&~hit&~p
                if best is None or bin(gate).count("1")<bin(best).count("1"):best=gate
                break
            x=y&live
    return best
def solve(seed):
    @lru_cache(None)
    def search(p,remaining):
        gate=frontier(p)
        if gate is None:return sites(p&~bits(ink))
        if remaining:
            for i in sites(gate):
                answer=search(p|(1<<i),remaining-1)
                if answer is not None:return answer
    for depth in range(len(free)-len(seed)+1):
        answer=search(bits(ink.union(seed)),depth)
        if answer is not None:
            assert len(answer)==depth+len(seed) and set(seed)<=set(answer)<=set(free)
            assert all(spans(ink.union(answer).difference(t)) for t in triples)
            return answer
    raise ValueError('No feasible design')
if __name__=='__main__':
    for start in [(),*plans]:
        result=solve(start)
        print(start,'total',len(result),result,flush=True)

    # Independent lower bound via direct enumeration and sample.py flood fill.
    from itertools import combinations
    for seed in [(),*plans]:
        pool=sorted(set(free)-set(seed))
        base=ink.union(seed)
        ordered=sorted(triples,key=lambda t: spans(base.difference(t)))
        tested=0
        for k in range(4):
            for extra in combinations(pool,k):
                assert any(not spans(base.union(extra).difference(t)) for t in ordered)
                tested+=1
        print('Rejected smaller layouts:',tested)
