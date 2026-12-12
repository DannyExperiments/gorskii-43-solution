"""Offline release checks for The Red Letters of Gorskii 43, using Python 3.10+."""
import csv
import hashlib
from itertools import product
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
LOG = ROOT/'verification/logs'
REVIEW = ROOT/'exploration/review'

def integrity():
    registered = set()
    for line in (ROOT/'SHA256SUMS').read_text(encoding='utf8').splitlines():
        h,name = line.split('  ',1)
        path = ROOT / name
        assert re.fullmatch('[a-f0-9]{64}',h) and name not in registered
        assert path.resolve().is_relative_to(ROOT) and not path.is_symlink()
        assert hashlib.sha256(path.read_bytes()).hexdigest()==h, f'Changed release file: {name}'
        registered.add(name)
    assert {'paper/manuscript.pdf','reading/signs.tsv','verify.py','.zenodo.json'}<=registered
    md=json.loads((ROOT/'.zenodo.json').read_text(encoding='utf8'))
    assert md['version']=='1.0.0' and md['doi']=='10.5281/zenodo.25131807'
    assert md['creators']==[{'name':'DannyExperiments'}] and md['access_right']=='open'
    citation=(ROOT/'CITATION.cff').read_text(encoding='utf8')
    assert md['doi'] in citation and md['title'] in citation
    for entry in registered:
        if not entry.endswith('.md'):
            continue
        f=ROOT/entry
        for href in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf8')):
            if href.startswith(('https://','#')):
                continue
            local=(f.parent/href.split('#')[0]).resolve()
            assert local.is_relative_to(ROOT) and local.exists(), (entry,href)
    print('Verified',len(registered),'release files, citation and internal links.')

def transcription():
    with (ROOT/'reading/signs.tsv').open(encoding='utf8') as f:
        signs=list(csv.DictReader(f,delimiter='\t'))
    assert [int(r['order']) for r in signs]==list(range(1,14))
    assert [r['address'] for r in signs]==[f'5.{j}.{t}' for j,t in product(range(3,8),'UL')]+['rim.1','rim.2','rim.3']
    for r in signs:
        x,y,u,v=(int(r[k]) for k in ['left','top','right','bottom'])
        assert 0<=x<u<=4288 and 0<=y<v<=2848 and len(r['letter'])==1
    for i in range(0,10,2):
        a,b=signs[i:i+2]
        assert a['left']==b['left'] and a['right']==b['right'] and int(a['bottom'])<int(b['top'])
    assert all(int(signs[i]['right'])<int(signs[j]['left']) for i,j in [(0,2),(2,4),(4,6),(6,8),(10,11),(11,12)])
    text=''.join(r['letter'] for r in signs)
    assert text=='ИОСИѲЪЗАѠНѢГА'
    print('Thirteen transcribed positions give',text[:6],text[6:])
    y=7162-5508
    assert y==1654 and [7162%n for n in (532,15,28,19)]==[246,7,22,18]
    d=(19*(y%19)+15)%30
    e=(2*(y%4)+4*(y%7)-d+34)%7
    assert divmod(d+e+114,31)==(3,25)
    print('Text dated June 1654. Julian Easter fell on 26 March.')
    with (ROOT/'manuscript/scans.tsv').open(encoding='utf8') as f:
        photos=list(csv.DictReader(f,delimiter='\t'))
    assert len(photos)==10 and all(p['original'].startswith('https://img.lib-fond.ru/') and p['original'].endswith('/'+p['image']) for p in photos)
    photo=next(p for p in photos if p['opening']=='187')
    d=ROOT/'visualization'
    page=(d/'template.html').read_text(encoding='utf8').replace('__RSL__',photo['original']).replace('__DIGEST__',photo['sha256']).replace('__TABLE__',json.dumps(signs,ensure_ascii=False,indent=1))
    assert page==(d/'explorer.html').read_text(encoding='utf8')
    print('Reader data, coordinates and image fingerprint agree.')

def run(p):
    return subprocess.check_output([sys.executable,'-B',str(p)], cwd=ROOT,
            env=dict(os.environ,PYTHONUTF8='1',PYTHONHASHSEED='0')).decode('utf8').replace('\r\n','\n')

def replay():
    jobs = [(REVIEW/(n+'.py'), LOG/(n+'.txt')) for n in ('verify','lunar_control','dial_control')]
    jobs += [(ROOT/'verification'/(n+'.py'),LOG/(n+'.txt')) for n in ('route','masked','word_first')]
    jobs += [(ROOT/'reading/grammar/test_pairs.py',ROOT/'reading/grammar/results.txt')]
    outputs={}
    for p,reference in jobs:
        text=run(p)
        baseline=reference.read_text(encoding='utf8')
        if baseline!=text:
            raise AssertionError(f'Output changed for {p.name}. Compare against {reference.name}.')
        outputs[p.stem]=text
        print('Reproduced',p.relative_to(ROOT).as_posix(),flush=True)
    forward=outputs['masked'].splitlines()
    backward=outputs['word_first'].splitlines()
    def results(lines):
        banks={}
        for line in lines:
            if line.startswith('('):
                banks[key].append(line)
            else:
                key=line
                banks[key]=[]
        return {k:sorted(v) for k,v in banks.items()}
    inverse=results(backward)
    for i,bank in enumerate(('headings','words')):
        target='headings' if not i else 'all tokens'
        start=next(i for i,line in enumerate(forward) if '?га | '+target+' | all pair orders' in line)
        total=int(forward[start+1].split()[-1])
        assert total==(1 if i==0 else 4)
        rows=sorted(forward[start+2:start+2+total])
        for address in ('calendar','broader'):
            assert rows==inverse[address+' '+bank+'.txt']
    print('Both searches agree on every masked match, including the three alternative layouts.')

if __name__=='__main__':
    if not __debug__ or sys.version_info<(3,10):
        raise SystemExit('Use Python 3.10+ without optimization.')
    integrity()
    transcription()
    replay()
    print('All offline checks passed. Transcriptions and interpretations require reader judgment.')
