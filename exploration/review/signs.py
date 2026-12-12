"""Geometric comparison of two manuscript marks with 21 known calendar signs.
Run python3 exploration/review/signs.py from the repository root. Needs Pillow, NumPy and SciPy.
The crops, thresholds and rules are exploratory and were chosen after inspection.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter, defaultdict
from PIL import Image
from scipy import ndimage
import numpy as np

ROOT=Path(__file__).resolve().parents[2]/"manuscript"
FILES={
    '156':('DSC_5008.JPG','5008','6ad787f715f20c7b4caf5017849cefdcbc59aa95c0015bfac166359b8f9efa81'),
    '170':('DSC_5023.JPG','5023','44e20135f6df5efb4d8c4c6340bad1665468a7ff0187df102c50cb73ce679745'),
    '187':('DSC_5042.JPG','5042','e1dadf1c0fc80dfaa3214bac32948516a1f94fefd208d16b9d77e5b86b5e1dfc'),
    '231':('DSC_5089.JPG','5089','1b35edd4a8c4bb1174c9d8314bd390ae8cf287f757b4ed40b046a44da0c70229')}
# PIL boxes. 231 uses the lunar row number. Uppercase tags denote a red margin key.
BOXES={
'231ь5':(1038,1130,1150,1214),'231ъ5':(1285,1130,1397,1214),
'231ѣ5':(1808,1135,1920,1215),'231Ъ5':(1959,1148,2041,1211),
'231ь8':(1038,1398,1150,1482),'231ъ8':(1285,1398,1397,1482),
'231ѣ8':(1814,1398,1926,1482),'231ъ11':(1285,1673,1397,1757),
'231ь16':(1037,2142,1149,2216),'231ъ16':(1285,2149,1397,2233),
'231ѣ16':(1834,2149,1946,2233),'231ъ19':(1285,2472,1397,2556),
'156ѣ':(3161,889,3290,1001),'156ъ':(3022,1617,3151,1729),
'156ь':(3022,2001,3151,2113),'170ѣ':(1660,650,1749,699),
'170ъ':(1523,1495,1612,1544),'170ь':(1520,1912,1609,1961),
'187ѣ1':(835,899,915,978),'187ь2':(971,906,1054,994),
'187ъ10':(1110,1137,1202,1219),'187?end':(1420,1868,1510,1950),
'187?rim':(1510,731,1578,774)}

def easter():
    # March 22 of the Julian calendar is key 1. Use a 532 year period.
    alphabet="абвгдежѕзиіклмнопрстуфхѿцчшщъыьѣюѧѫ"
    cols={v:j for row in ((1,13,25,9,21,5,17),(18,2,14,26,10,22,6),
              (7,19,3,15,27,11,23),(12,24,8,20,4,16,28)) for j,v in enumerate(row)}
    cells=defaultdict(list)
    for am in range(7001,7533):
        y=am-5508
        d=(19*(y%19)+15)%30
        e=(2*(y%4)+4*(y%7)-d+34)%7
        cells[1+(am-1)%19,cols[1+(am-1)%28]].append(d+e)
    assert len(cells)==133 and all(len(a)==4 and len(set(a))==1 for a in cells.values())
    controls=[]
    for r in range(1,20):
        row=''.join(alphabet[cells[r,c][0]] for c in range(7))
        key=min(row, key = alphabet.index)
        if key in 'ьъѣ': controls.append('231'+key.upper()+str(r))
        for c,s in enumerate(row):
            if s in 'ьъѣ':
                assert c=={'ь':0,'ъ':2,'ѣ':6}[s]
                controls.append('231'+s+str(r))
    assert set(controls)=={t for t in BOXES if t.startswith('231')}
    print('Arithmetic check on f. 123v',len(controls),'signs in rows',sorted({int(s[4:]) for s in controls}))

def sample():
    images={}
    for n,(local,photo,h) in FILES.items():
        path=ROOT/local
        assert sha256(path.read_bytes()).hexdigest()==h
        with Image.open(path) as im:
            assert im.size==(4288,2848)
            for tag,box in BOXES.items():
                if tag.startswith(n):
                    images[tag]=np.asarray(im.crop(box).convert('RGB'),dtype=int)
    return images

def features(raw,tag,t,filtered):
    red=tag[:3] in ('170','187') or tag[3]=='Ъ'
    r,g,_=raw.transpose(2,0,1)
    mask=(r-g>t) if red else ((g<t+5)&(r<t+60))
    if filtered:
        mask=ndimage.median_filter(mask.astype(np.uint8),size=3)>0
    if tag.startswith('231'):
        mask[:,:3]=0
        mask[:,105:]=0
    labels,n=ndimage.label(mask,np.ones((3,3)))
    sizes=np.bincount(labels.ravel())
    sizes[0]=0
    good=np.flatnonzero(sizes>=0.15*max(sizes))
    mask=np.isin(labels,good)
    yy,xx=np.where(mask)
    body=mask[yy.min():yy.max()+1,xx.min():xx.max()+1]
    h,w=body.shape
    gaps=[max(np.diff(np.where(row)[0]),default=0)/w for row in body[int(.35*h):int(.53*h)]]
    def edge(low,high):
        return max(np.where(body[int(low*h):int(high*h)].sum(axis=0)>=2)[0],default=-2)
    return float(np.median(gaps)),int(edge(0,.50)-edge(.62,.94))

def guess(gap,overhang):
    if gap<.10:return 'ь'
    return 'ѣ' if overhang>0 else 'ъ'

def run():
    easter()
    scans=sample()
    controls=[k for k in scans if k[3]!='?']
    print('Control counts',Counter(k[3].lower() for k in controls))
    for tag,raw in scans.items():
        gap,ext=features(raw,tag,90,False)
        print('Base',tag,round(gap,3),ext,guess(gap,ext))
    good=Counter()
    for filt in (False,True):
        for t in range(65,126,5):
            out={tag:guess(*features(raw,tag,t,filt)) for tag,raw in scans.items()}
            errors=sorted(k for k in controls if out[k]!=k[3].lower())
            pair=out['187?end']+out['187?rim']
            good[bool(errors),pair]+=1
            print('median filter',filt,'threshold',t,'missed',errors,'two readings',pair)
    print('Any control errors, readings and number of settings',good)
    assert sum(good.values())==26
    assert good[False,'ъѣ']==10
    assert all(pair[0]=='ъ' and (err or pair[1]=='ѣ') for err,pair in good)
if __name__=='__main__':run()
