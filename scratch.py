"""Independent replay of the fixed layouts. Run with Python 3.9+."""
from pairs import scored, pairs, ink, spans, w, h

plans = [(41,42,45), tuple(scored[0]['added'])]
assert plans[1] == (52,53,55)
rows = [list(range(y*w,(y+1)*w)) for y in range(h)]
columns = list(zip(*rows))
triples = [tuple(line[k:k+3]) for line in rows+columns for k in range(len(line)-2)]
assert len(set(triples)) == len(triples) == 108

def outcomes(hit):
    return tuple(spans(ink.union(plan).difference(hit)) for plan in plans)

def failures(marks):
    return tuple(sum(not state for state in column) for column in zip(*(outcomes(hit) for hit in marks)))

if __name__ == '__main__':
    for marks, expected in [(pairs,(4,0)),(triples,(13,7))]:
        counts = failures(marks)
        assert counts == expected
        print(len(marks), 'scratches, failures for A and B:', counts)
    assert outcomes((29,41)) == (False,True)
    assert outcomes((29,41,53)) == (False,False)
