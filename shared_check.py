"""Cross-check shared.py using NumPy and the edge-energy solver.
Run python3 -B shared_check.py. Synthetic network only. OpenAI Codex assisted.
"""

from conductance import conductance
from scratch_current import current,films
from itertools import combinations
def near(a,b):
 return abs(a//12-b//12)+abs(a%12-b%12)<=1
cuts=[p for p in combinations(range(72),2) if near(*p)]
damage=cuts+[x+y for x,y in combinations(cuts,2) if not any(near(i,j) for i in x for j in y)]
assert len(damage)==6909
def attached(nodes):
 # A floating island has zero minimum edge energy at any constant
 # potential. Remove these undetermined degrees of freedom before solving.
 seen={i for i in nodes if i%12 in (0,11)}
 stack=list(seen)
 while stack:
  i=stack.pop()
  for j in (i-1,i+1,i-12,i+12):
   if j in nodes and j not in seen and near(i,j):
    stack.append(j)
    seen.add(j)
 return seen

sample=films[1].difference([19,20,49,61])
print("Isolated sites", sorted(sample-attached(sample)), "raw",conductance(sample),"attached",conductance(attached(sample)))
error=0
for hit in damage:
 a,b=(film.difference(hit) for film in films)
 x,y=current(a),current(b)
 if 55 in hit:assert x<=y
 else:assert x>=y
 error=max(error,abs(conductance(attached(a))-float(x)),abs(conductance(attached(b))-float(y)))
assert error<1e-10
print(len(damage),error)
