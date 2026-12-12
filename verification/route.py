"""Enumerate a defined family of 64 scans before using any transcribed letters."""
from itertools import product
from pathlib import Path
import csv

# Each spot is an address (position from left to right and top to bottom, tier).
# 0 is the upper tier with black numbers 1..30, 1 the red tier immediately below.
# Positions 31..35 are addresses only, not numerals visible in the source.
def visit(reverse_bands,reverse_columns,lower_first,pair_first,alternate,turn_at_band):
    bands=list(range(5))
    if reverse_bands:bands.reverse()
    for bi,b in enumerate(bands):
        cols=list(range(1+7*b,8+7*b))
        if reverse_columns ^ bool(turn_at_band and bi%2):cols.reverse()
        tiers=[1,0] if lower_first else [0,1]
        outside,inside=(cols,tiers) if pair_first else (tiers,cols)
        for j,u in enumerate(outside):
            for v in (inside[::-1] if alternate and j%2 else inside):
                yield (u,v) if pair_first else (v,u)

def controls():
    geo={}
    for flags in product([False,True],repeat=6):
        path=list(visit(*flags))
        assert len(set(path))==len(path)==70
        indices={k:i for i,k in enumerate(path)}
        order=[k for k,t in path if k<=30 and t==0]
        gaps=[indices[i,1]-indices[i,0] for i in range(1,31)]
        geo[flags]=(order==list(range(1,31)),all(abs(d)==1 for d in gaps),all(d==1 for d in gaps))
    for i in (1,2,3):
        ok=[k for k,v in geo.items() if all(v[:i])]
        print('Requirements through step',i,len(ok),'routes of',len(geo))
        if i>1:print('Flags',ok)
    assert len(ok)==1
    return ok[0]


def read():
    with (Path(__file__).resolve().parents[1]/'reading/signs.tsv').open(encoding='utf8') as handle:
        letters = {r['address']:r['letter'] for r in csv.DictReader(handle,delimiter='\t')}
    winner = controls()
    positions = [(i-28, 'UL'[t]) for i,t in visit(*winner) if i>30]
    body = ''.join(letters[f'5.{c}.{t}'] for c,t in positions)
    rim = ''.join(letters[f'rim.{i}'] for i in (1,2,3))
    print('Unnumbered positions in the final band',positions)
    print('Body',body)
    print('Upright top edge, read from the left',rim)
    cut, = [i+1 for i,c in enumerate(body) if c in 'ЪЬ']
    print('Split after the only yer',body[:cut],body[cut:]+rim)
    print('If the upper strip is reversed',body[cut:]+rim[::-1])
    assert (body, rim, cut)==('ИОСИѲЪЗАѠН','ѢГА',6)

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    read()
