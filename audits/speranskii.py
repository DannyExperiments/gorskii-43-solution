"""Identify scan pages for inspection. Accept a local IA *_djvu.xml file."""
import re,hashlib,sys
from pathlib import Path
from xml.etree import ElementTree as ET
b=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(b).hexdigest()=='82d4af5e09ae222d63d27f42a78db25626799bdc87ff6770c068976eb0156791'
pages=ET.fromstring(b).findall('.//OBJECT')
assert len(pages)==165
text=[' '.join(w.text or '' for w in p.iter('WORD')) for p in pages]
print('Internet Archive 1929_20241229, one-based PDF pages,',len(text),'OCR pages')
for s in ('горск','заон','онег','за[оѡ]н[еѣ]г','[иіi][оѡ]си[фѳ]','1654','7162','пасхал','лунник','тридес[яѧ]т','гранех','скры.{0,5}срама','полуглас','самоглас','припр[яе]ж','грамматич','киновар','червлен'):
    hits=[n for n,t in enumerate(text,1) if re.search(s,t,re.I)]
    print(s,hits)
