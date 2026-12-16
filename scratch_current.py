"""Exact two-terminal conductance on a synthetic strip, with ideal contacts.
Run python3 -B scratch_current.py from the extracted repository.
Generated with OpenAI Codex. No measured material properties.
"""
from fractions import Fraction
from itertools import combinations
from pairs import ink, pairs, w, spans

def current(nodes):
    # Short the left contacts to L, the right contacts to R.
    # Eliminate interior nodes with exact star-mesh transformations.
    def terminal(i):
        return 'L' if i%w==0 else 'R' if i%w==w-1 else i
    g={terminal(i):{} for i in sorted(nodes)}
    def add(x,y,value):
        if x!=y:
            g[x][y]=g[y][x]=g[x].get(y,0)+value
    for x,y in pairs:
        if x in nodes and y in nodes:
            add(terminal(x),terminal(y),Fraction(1))
    for x in sorted(nodes):
        if terminal(x)!=x: continue
        neighbors=g.pop(x)
        total=sum(neighbors.values())
        for y in neighbors:
            del g[y][x]
        for y,z in combinations(neighbors,2):
            add(y,z,neighbors[y]*neighbors[z]/total)
    return g.get('L',{}).get('R',Fraction(0))

designs=[(52,53,55),(52,53,66)]
films=[ink.union(d) for d in designs]
def readings(cut):
    layers=[f.difference(cut) for f in films]
    assert all(map(spans,layers))
    return tuple(map(current,layers))

if __name__=='__main__':
    from json import dumps
    base=readings(())
    results=[]
    for cut in pairs:
        values=readings(cut)
        hits=[len(set(cut)&film) for film in films]
        assert all(0<v<=initial for v,initial in zip(values,base))
        results.append([*cut,*map(float,values),*hits])
    payload=dict(ink=sorted(ink),base=list(map(float,base)),rows=results)
    print(dumps(payload,separators=(',',':')))
