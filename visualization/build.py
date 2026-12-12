"""Build the self-contained reader and original SVG from the 13 transcribed signs."""
import csv
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def data(p):
    with (ROOT/p).open(encoding='utf8') as f:
        return list(csv.DictReader(f,delimiter='\t'))
rows=data('reading/signs.tsv')
scan=next(r for r in data('manuscript/scans.tsv') if r['opening']=='187')
chars=''.join(r['letter'] for r in rows)
assert chars=='ИОСИѲЪЗАѠНѢГА'
paper='#f8f5ed'
ink='#123d3b'
red='#902f1d'
s=[f'''<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="410" viewBox="0 0 1120 410" role="img" aria-labelledby="title desc">
<title id="title">The last band of the lunar table and its upper border</title>
<desc id="desc">Black 29 and 30 each sit over a red key. Five remaining pairs read ИО СИ ѲЪ ЗА ѠН. The three letters at the top complete the byname with ѢГА.</desc>
<rect width="1120" height="410" fill="{paper}"/>
<g text-anchor="middle" fill="{ink}" font-family="Georgia, Noto Serif, DejaVu Serif, serif">''']
def text(x,y,t,size,color=ink,sans=False,w=600):
    face=' font-family="Arial, Noto Sans, sans-serif"' if sans else ''
    s.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{color}"{face}>{t}</text>')
def box(x,y,w,h,c):
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
text(139,54,'NUMBERED DAYS',17,ink,True)
text(414,54,'PERSONAL NAME',17,red,True)
text(696,54,'BYNAME',17,red,True)
text(953,54,'UPPER BORDER',17,red,True)
for j,(u,l) in enumerate(zip(['КѲ','Л',*chars[0:10:2]],['Ш','К',*chars[1:10:2]])):
    x=31+110*j
    box(x,76,105,159,'#e2eae4' if j<2 else '#f0ddc8' if j<5 else '#f4e8d7')
    text(x+52.5,131,u,40,ink if j<2 else red)
    text(x+52.5,211,l,40,red)
    if j<2:
        box(x+10,153,85,1,'#acc4ba')
    else:
        s.append(f'<path d="M{x+52} 141v27m-6 -7l6 7 6 -7" fill="none" stroke="{red}" stroke-width="2"/>')
    text(x+52.5,273,('29','30')[j] if j<2 else u+l,23,ink if j<2 else red,True)
for j,c in enumerate(chars[10:]):
    box(831+83*j,76,78,159,'#f4e8d7')
    text(870+j*83,170,c,38,red)
text(954,273,'ѢГА',23,red,True)
box(31,308,1044,77,ink)
text(553,359,'Иосиѳъ Заѡнѣга    /    Иосиф Заонега',33,paper)
s.append('</g></svg>')
(ROOT/'assets'/'reading.svg').write_text('\n'.join(s)+'\n',encoding='utf8')
d=Path(__file__).resolve().parent
source=(d/'template.html').read_text(encoding='utf8')
output=source.replace('__RSL__',scan['original']).replace('__DIGEST__',scan['sha256']).replace('__TABLE__',json.dumps(rows,ensure_ascii=False,indent=1))
(d/'explorer.html').write_text(output,encoding='utf8')
