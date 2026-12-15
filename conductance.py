"""Independent check for losses.html. Run python3 -B conductance.py with NumPy.
Equal link weights and ideal contacts. No physical measurements.
Generated with OpenAI Codex. sample.py also prints its smaller repair counts.
"""
from itertools import combinations
import numpy as np
from sample import ink, spans

# The three minimum repairs, ordered as in losses.py.
patches = [(18,19), (19,70), (70,71)]
layouts = [ink.union((60,64,65,66), pair) for pair in patches]

def conductance(nodes):
    # Minimize edge energy with boundary potentials 1 and 0, including floating islands.
    edges=[(i,j) for i,j in combinations(sorted(nodes),2) if abs(i//12-j//12)+abs(i%12-j%12)==1]
    interior=[i for i in nodes if i%12 not in [0,11]]
    a=np.zeros((len(edges),len(interior)))
    b=np.zeros(len(edges))
    for k,(i,j) in enumerate(edges):
        for v,sign in [(i,1),(j,-1)]:
            if v in interior:a[k,interior.index(v)]=sign
            elif v%12==0:b[k]-=sign
    res=a@np.linalg.lstsq(a,b,rcond=None)[0]-b
    return float(res@res)
base=[conductance(x) for x in layouts]
rows=[]
for t in combinations(sorted(set.intersection(*layouts)),2):
    val=[conductance(x.difference(t)) for x in layouts]
    assert all((g>1e-9)==spans(x.difference(t)) for g,x in zip(val,layouts))
    ratios=[g/h for g,h in zip(val,base)]
    assert max(ratios)<1+1e-10
    rows.append([list(t),val,ratios])

connected = [r for r in rows if min(r[1]) > 1e-9]
widest = max(connected, key=lambda r: max(r[2]) - min(r[2]))
assert len(rows) == 703 and len(connected) == 501
assert widest[0] == [54,59]
assert [round(100*f,1) for f in widest[2]] == [50.4,44.1,96.9]
print(len(connected), 'of', len(rows), 'keep all three connected')
print('Largest spread among those pairs:', widest[0])
for patch,g0,g1,f in zip(patches,base,widest[1],widest[2]):
    print(f'C + {patch}: {g0:.5f} -> {g1:.5f}, {100*f:.1f}% retained')
