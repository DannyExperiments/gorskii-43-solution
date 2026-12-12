"""Gorskii 43. A second lunar diagram as a control on folio 79v.
All transcriptions are manual. Keep the inscription out of the test.
Use python3 dial_control.py [../../manuscript] in this directory. No scans needed for the
comparison. Optional path verifies the four extra local source files.
"""
from hashlib import sha256
from sys import argv
from pathlib import Path
from collections import Counter
from itertools import product
from lunar_control import OBS

# f. 49r, viewer 156 right, DSC_5008. Only the 35 large black cells.
# ѧ, ѫ are conventional positional labels for the two yus shapes.
GRID = ('гірцѣ','дксчю','елтшѧ','жмущѫ','ѕнфъа','зохыб','ипѿьв')
# f. 66r, viewer 173 right, DSC_5026. Outer ring, from the top clockwise.
RING = (1,12,23,4,15,26, 7,18,29,10,21,2, 13,24,5,16,27,8,
        19,30,11,22,3,14, 25,6,17,28,9,20)
FILES = {156:('5008','6ad787f715f20c7b4caf5017849cefdcbc59aa95c0015bfac166359b8f9efa81'),
         173:('5026','8ed69b197360d0a94576a7333845a6dd917f5e02ada8f67c9879d0b84347ed1e'),
         179:('5033','f0f7043df5304d8a427988e226b3b5e47313e611e491ee7c690124eaaca6db56'),
         188:('5044','90bddac41485426c56d06ddc3af4dbc34c887f5203fdb224598fa7d2c98ac0a2')}

def ordered(ring, stream):
    t = dict(zip(ring, stream, strict=True))
    return ''.join(t[x] for x in range(1,31))

def control():
    assert RING == tuple(1+i*11%30 for i in range(30))
    assert len(set(''.join(GRID))) == 35
    assert len(OBS)==30
    print('f.66r gives the following order for f.79v')
    cols = []
    for c in reversed(range(5)):
        g = ''.join(GRID[r][c] for r in (0,1,2,4,5,6))
        a = RING[len(cols)*6:len(cols)*6+6]
        print('Column', c+1, a, g, ''.join(OBS[i-1] for i in a))
        cols.append(g)
    pred = ordered(RING,''.join(cols))
    print('Prediction', pred, 'observed', OBS)
    diff = [(i,a,b) for i,(a,b) in enumerate(zip(pred,OBS),1) if a!=b]
    print('Differences as (number, predicted, observed)',diff)
    assert diff == [(16,'ф','ѳ'),(26,'в','п')]
    # Compare all straight orientations, omitted rows and starting phases.
    # Keep edge-to-edge progression. No switching direction between columns.
    # Fix the dial clockwise since reversing both traversals is redundant.
    scores = Counter()
    omitted = []
    best = []
    for skip, dc, dr, axis in product(range(7),(1,-1),(1,-1),('cols','rows')):
        c=range(5)[::dc]
        r=[j for j in range(7) if j!=skip][::dr]
        s=''.join(GRID[i][j] for j in c for i in r) if axis=='cols' else ''.join(GRID[i][j] for i in r for j in c)
        for p in range(30):
            d=RING[p:]+RING[:p]
            f=ordered(d,s)
            hits=sum(a==b for a,b in zip(f,OBS))
            scores[hits]+=1
            masked = sum(a==b for j,(a,b) in enumerate(zip(f,OBS),1) if j not in (1,2,10))
            omitted.append((masked,skip+1,dc,dr,axis,d[0],f[0]+f[1]+f[9]))
            if hits>=27:best.append((hits,skip+1,dc,dr,axis,d[0]))
    print('routes',sum(scores.values()), 'high scores',sorted(scores.items(),reverse=True)[:5])
    print('at least 27 matches (matches, omitted row, column step, row step, axis, initial number)',best)
    assert best == [(28,4,-1,1,'cols',1)]
    omitted.sort(reverse=True)
    print('Exclude 1, 2, 10. Top two of 1,680 and the predictions', omitted[:2])
    assert omitted[0] == (25,4,-1,1,'cols',1,'ѣьъ')
    assert omitted[1][0]==22
    return pred

if __name__=='__main__':
    if len(argv)>1:
        for k,(num,h) in FILES.items():
            assert sha256((Path(argv[1])/('DSC_%s.JPG'%num)).read_bytes()).hexdigest()==h
            print(k,num,'OK')
    control()
