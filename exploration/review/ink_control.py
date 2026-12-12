"""Compare the two difficult signs with controls under 1, 2, and 10.
Use python3 ink_control.py originals/DSC_5042.JPG (Pillow required).
All coordinates were selected by a reader after seeing the candidate.
This measures a feature. It does not recognize letters independently.
"""
from hashlib import sha256
from pathlib import Path
import sys
from PIL import Image
from verify import SCANS

# x bounds, top-stroke y bounds, bowl y bounds. Exclude rulings and baseline tails.
BANDS = {
    '1':    (836,915,913,927,937,957),
    '10':   (1113,1198,1143,1155,1164,1179),
    'end':  (1430,1495,1881,1892,1902,1918),
    'rim':  (1510,1580,731,741,748,761),
}
# Compare the red vertical on the left of the signs with the single
# upright in the soft sign under 2. See the scan for visual confirmation.
SLICES = {'1':(837,914,934), '2':(973,1052,937),
          '10':(1118,1198,1160),'end':(1426,1496,1898),'rim':(1506,1583,744)}
SLOTS=[(804,854),(966,1041),(1157,1223),(1323,1395),(1505,1579),(1678,1747),(1843,1905)]
def run(path):
    assert sha256(path.read_bytes()).hexdigest()==SCANS['5042']
    im=Image.open(path).convert('RGB')
    p=im.load()
    def rg(x,y):
        r,g,_=p[x,y]
        return r-g
    for threshold in range(65,126,10):
        def red(x,y):
            return rg(x,y)>threshold
        def overhang(x1,x2,y1,y2,y3,y4):
            def edge(lo,hi):
                return max(x for x in range(x1,x2) if sum(red(x,y) for y in range(lo,hi))>=2)
            return edge(y1,y2)-edge(y3,y4)
        def count(lo,hi,y):
            s=''.join('1' if red(x,y) else '0' for x in range(lo,hi))
            return sum(len(r)>1 for r in s.split('0'))
        features=[overhang(*b) for b in BANDS.values()]
        strokes=[count(*b) for b in SLICES.values()]
        slots=[sum(red(x,y) for x in range(a,b) for y in range(740,766)) for a,b in SLOTS]
        print('threshold',threshold,'projections [1 10 end rim]',features,
              'ink runs [1 2 10 end rim]',strokes,'header ink pixels',slots)
        assert [f>0 for f in features]==[True,False,False,True]
        assert strokes==[2,1,2,2,2]
        assert [bool(n) for n in slots]==[False]*4+[True]*3
    print('Speck to right of frame A, peak red minus green',
          max(rg(x,y) for x in range(1895,1906) for y in range(753,762)))
if __name__=='__main__':
    run(Path(sys.argv[1]))
