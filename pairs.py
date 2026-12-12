"""Reproduce the fixed-strip comparison with the independent Python search."""
from sample import valid,ink,spans,w,h
import json
pairs=[(i,j) for i in range(w*h) for j in (i+1,i+w) if j<w*h and abs(i%w-j%w)+abs(i//w-j//w)==1]
assert len(pairs)==126 and len(set(pairs))==126
def measure(q):
    printed=ink.union(q)
    fails=[p for p in pairs if not spans(printed.difference(p))]
    live=[p for p in pairs if set(p)<=printed]
    return dict(added=q,disconnected=len(fails),horizontal=sum(b-a==1 for a,b in fails),vertical=sum(b-a==w for a,b in fails),both_printed=len(live),both_fail=sum(p in live for p in fails),failures=fails)
scored=sorted(map(measure,valid),key=lambda r:(r['disconnected'],r['added']))
if __name__=='__main__':
    print(json.dumps(dict(original=measure(()),optimal=scored)))
