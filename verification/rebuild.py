"""Rebuild all vocabulary comparisons from local source files.

Supply Kuznetsov's book and either a local calendar folder or --fetch-calendar.
Use Python 3.10+ and Poppler pdftotext. The full word lists stay in memory.
"""
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
import argparse
import re
import subprocess
from urllib.request import urlopen

import masked
import word_first

HERE = Path(__file__).resolve().parent
BOOK = "a9b62f04c8890a007c9a6997b559441324afb22bd9c54665f682ab802e8e32f8"
INDEX = "https://days.pravoslavie.ru/ABC/"
EXPECTED = {
    "calendar": (938, "854c0bfed5d1b5672efc2540d742be35f8a35a2a08ec4f587472b6b58e2adb37"),
    "broader": (1312, "d1eff045937e6e6d14758649ee6a3415ff36e496cfc63ee20a6d4f1315db6370"),
    "headings": (3064, "dda221670879dd31d4b065ee4eb905bdb14f7b994c3a3390f7bd0b2f002c432a"),
    "words": (38597, "cde6b1eba0dc61d5647c148de907ccf1c081ebd0614aa37dd8e8a79ffde5eae5"),
}
ANCHOR = re.compile(r"""<a\b[^>]*href=["'](?:#|/name/)[^"']+["'][^>]*>\s*([А-ЯЁа-яё]{2,24})\s*</a>""", re.I)

def encoded(words):
    return ("\n".join(sorted(words)) + "\n").encode("utf8")

def verify(name, words):
    observed = (len(words),sha256(encoded(words)).hexdigest())
    print(name, *observed, flush=True)
    if observed != EXPECTED[name]:
        raise SystemExit(f'Input changed for {name}. Check the edition or extraction rules.')

def calendar(path=None):
    def get(name):
        if path is not None:
            return (path / name).read_text(encoding='utf8')
        url = INDEX if name=='index.html' else "https://days.pravoslavie.ru/abc/" + name
        with urlopen(url,timeout=40) as r:
            return r.read().decode('utf8')
    files = sorted(set(re.findall(r"""href=["']/abc/([567]_[0-9]+\.html)["']""",get("index.html"))))
    assert len(files)==76 and sum(k.startswith("7_") for k in files)==24
    a, b = set(), set()
    for filename in files:
        names = {masked.fold(w).rstrip("ъь") for w in ANCHOR.findall(get(filename))}
        b.update(names)
        if filename.startswith("7_"):
            a.update(names)
    return a,b

def dictionary(path):
    if sha256(path.read_bytes()).hexdigest() != BOOK:
        raise SystemExit("Use the cited 2020 Kuznetsov PDF with the documented SHA-256.")
    text = subprocess.check_output(['pdftotext','-layout',str(path.resolve()),'-']).decode('utf8')
    def extract(pattern):
        return {masked.fold(w) for w in re.findall(pattern,text)}
    return extract(r'(?m)^\s*([А-ЯЁ]+)\s*:'),extract(r'[а-яёА-ЯЁ]+')

def patterns():
    # Generate the queries for each side independently, before any lookup.
    left, right = set(), set()
    for omit in (masked.HIDDEN, ()):
        pairs, edge = masked.blocks(omit)
        for order in permutations(pairs):
            for direction in product((1,-1),repeat=5):
                body = ''.join(p[::sign] for p,sign in zip(order,direction))
                for gap,strip in product(range(11),(edge,edge[::-1])):
                    text = body[:gap]+strip+body[gap:]
                    for cut in range(2,12):
                        left.add(text[:cut])
                        right.add(text[cut:])
    assert len(left)==len(right)==257682
    return left, right

def reduced(words, queries):
    find = masked.make_lookup(words)
    retained = set()
    for q in queries:
        retained.update(find(q))
    return retained

def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('pdf',type=Path)
    which = cli.add_mutually_exclusive_group(required=True)
    which.add_argument('--fetch-calendar',action='store_true')
    which.add_argument('--calendar',type=Path,metavar='HTML_FOLDER')
    cli.add_argument('--write',type=Path,metavar='EMPTY_FOLDER',help='Export reduced data separately.')
    args = cli.parse_args()
    head,words = dictionary(args.pdf)
    small,broad = calendar(args.calendar)
    sources = dict(calendar=small,broader=broad,headings=head,words=words)
    for label,s in sources.items():
        verify(label,s)
    left,right = patterns()
    output = args.write or HERE/'data'
    if args.write:
        output.mkdir(parents=True,exist_ok=True)
        if list(output.iterdir()):
            raise SystemExit('Select an empty output directory.')
    subsets = {}
    for label,source in sources.items():
        picked = reduced(source, left if label in ['calendar','broader'] else right)
        dest = output/(label+'.txt')
        if args.write:
            dest.write_bytes(encoded(picked))
        assert dest.read_bytes()==encoded(picked)
        subsets[label]=picked
        print('Individually compatible strings',label,len(picked),flush=True)
    # Verify complete lists against the smaller files with a different algorithm.
    for a,b in product(('calendar','broader'),('headings','words')):
        full = word_first.check(sources[a],sources[b])
        assert full==word_first.check(subsets[a],subsets[b])
        print(a,b,len(full),'full and reduced results identical')
    assert [w for w in head if set('заеогн')<=set(w)]==['заонега']
    print('The only heading containing all six normalized Moscow types is заонега.')

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable Python assertions.')
    main()
