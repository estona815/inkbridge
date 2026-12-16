"""Verify both rankings against exact currents. Synthetic cases, OpenAI Codex."""
import json
from pathlib import Path
from scratch_current import readings, pairs

def compare(a,b):
    return 'Tie' if a==b else 'B' if a>b else 'Alternative'

def check():
    page=Path(__file__).with_name('current.html').read_text()
    data=json.JSONDecoder().raw_decode(page.split('const data=',1)[1])[0]
    x,y=readings(())
    assert list(map(float,(x,y)))==data['base']
    cases={}
    flips=[]
    for i,j,a,b,*_ in data['rows']:
        p,q=readings((i,j))
        assert [a,b]==[float(p),float(q)]
        ranks=compare(p,q),compare(p/x,q/y)
        assert ranks==(compare(a,b),compare(a/float(x),b/float(y)))
        if (p-q)*(p*y-q*x)<0:
            flips.append((i,j))
        cases[i,j]=ranks
    assert len(cases)==len(data['rows'])==126 and set(cases)==set(pairs)
    assert sorted(flips)==[(44,45),(44,56)]
    return cases

if __name__=='__main__':
    print(len(check()),'rankings verified. Reversals at 44 + 45 and 44 + 56.')
