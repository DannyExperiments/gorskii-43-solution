"""Optional checks of library photographs. No network unless --fetch is given.

Example: python3 manuscript/check_sources.py --fetch --pixels
"""
import argparse
import csv
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from urllib.request import urlopen
from urllib.parse import urlsplit

FOLDER = Path(__file__).resolve().parent
ROOT = FOLDER.parent

def sample():
    with (FOLDER/'scans.tsv').open(encoding='utf8') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def check(r, fetch):
    path = FOLDER/r['image']
    assert path.parent==FOLDER and path.name.startswith('DSC_') and path.suffix=='.JPG'
    if not path.exists() and fetch:
        url = r['original']
        u = urlsplit(url)
        assert u.scheme=='https' and u.netloc=='img.lib-fond.ru' and u.path.endswith('/'+path.name)
        with urlopen(url,timeout=60) as f:
            data = f.read(21000000)
        if sha256(data).hexdigest()!=r['sha256']:
            raise ValueError('Unexpected image digest for '+path.name)
        with path.open('xb') as f:
            f.write(data)
    if not path.exists():
        raise SystemExit('Missing '+path.name+'. Obtain the scans separately or use --fetch.')
    if sha256(path.read_bytes()).hexdigest()!=r['sha256']:
        raise ValueError('Unexpected local digest for '+path.name)
    print('Verified opening',r['opening'],r['folio'],path.name,flush=True)

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--fetch',action='store_true',help='Fetch missing scans directly from the library, approximately 65 MiB.')
    cli.add_argument('--pixels',action='store_true',help='Run optional image comparisons. See verification/requirements.txt.')
    args=cli.parse_args()
    for row in sample():
        check(row,args.fetch)
    if args.pixels:
        scripts=ROOT/'exploration/review'
        for name,params in [('verify',[FOLDER]),('dial_control',[FOLDER]),('signs',[]),('ink_control',[FOLDER/'DSC_5042.JPG'])]:
            if name=='verify':params=['--scans',FOLDER]
            out=subprocess.check_output([sys.executable,'-B',str(scripts/(name+'.py')),*params],cwd=ROOT)
            if name in ('signs','ink_control'):
                log=(ROOT/'verification/logs'/(name+'.txt')).read_bytes()
                if out.replace(b'\r\n',b'\n')!=log:
                    raise ValueError('Image log changed for '+name+'. Review the output on this system.')
            print(name,'passed')
if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    main()
