"""Reproduce the proposed readings after checking the transcription on f. 79v.
Only standard Python is needed. Pass --scans to hash library images.
"""
from hashlib import sha256
from itertools import product
from pathlib import Path
import argparse
import urllib.parse

# Transcribe the ten cells and the separate border before expanding any name.
# The 2nd row 4th letter has a thin diagonal crossbar. The leftmost border
# letter meets the red ruling. Enter the two alternatives separately below.
TOP='исѳзѡ'
BOTTOM='оиъан'
VOWELS='аеиіоѣѡѵ'
CONSONANTS='бвгджѕзклмнпрстфхцчшщѯѱѳ'
SEMI='жѕзлмнрсцчшщѯѱ'
SCANS={
'5042':'e1dadf1c0fc80dfaa3214bac32948516a1f94fefd208d16b9d77e5b86b5e1dfc',
'5049':'d79f445d95ec80cf89ab9ebbf98d1ae4b216c3c32d482704c93278ff1ddae24d',
'5095':'54119b31ab186429bca536c6abb775de0218e670f42fe3e3932604599694683b',
'5096':'47ae4aed51a1fa5fb8688ad1aacb863cbf51301f04610531b8be8987a830ce62'}
def url(number):
    return 'https://img.lib-fond.ru/'+urllib.parse.quote(
        'РГБ/Ф.79 Собрание рукописных книг прот. А. В. Горского/JPG/ф.79 №43/DSC_'+number+'.JPG')

def scan_check(folder):
    out=Path(folder)
    out.mkdir(exist_ok=True,parents=True)
    for n,expected in SCANS.items():
        path=out/f'DSC_{n}.JPG'
        if sha256(path.read_bytes()).hexdigest()!=expected:
            raise ValueError(f'Local file differs for {n}')
        print(n,'OK')

def grammar():
    # The thesis being tested is that the ordinals give distinct letters.
    return SEMI[2]+''.join(VOWELS[i-1] for i in (1,6,7))+''.join(CONSONANTS[i-1]for i in (3,11))

def paths(bottom):
    for row_start,col_start,outer in product((1,-1),(1,-1),('row','column')):
        rows=(TOP,bottom)[::row_start]
        rows=[row[::col_start]for row in rows]
        parts=rows if outer=='row' else zip(*rows)
        yield (row_start,col_start,outer),''.join(''.join(chunk)for chunk in parts)

def normalize(x):
    return x.translate(str.maketrans('ѡѣѳі','оефи')).rstrip('ъь')

def test():
    print('Year remainders', [7162%n for n in (532,15,28,19)])
    assert [7162%n for n in (532,15,28,19)]==[246,7,22,18]
    print('Byname inventory according to the Moscow grammar',grammar())
    assert grammar()=='заѣѡгн'
    print('Ordinary rectangular paths')
    for route,chars in paths(BOTTOM):
        print(route,chars)
    print('Tests. Try both readings of two letters and both header directions.')
    ok=[]
    for x,h,k in product(('а','л'),('ѣ','ъ'),(1,-1)):
        for route,chars in paths(BOTTOM[:3]+x+BOTTOM[4:]):
            given=chars[:6]
            byname=chars[6:]+(h+'га')[::k]
            if given=='иосиѳъ' and set(byname)==set(grammar()):
                ok.append((x,h,k,route,given,byname))
    print('Fits to independently attested given name and the six-letter inventory',len(ok))
    for x,h,k,route,given,byname in ok:
        print('header direction',k,'grid',route,given,byname,'=>',normalize(given),normalize(byname))
    assert len(ok)==2
    assert {r[-1] for r in ok}=={'заѡнѣга','заѡнагѣ'}
    print('In normal left-to-right order on the upper strip',ok[0][-2:])
    print('This checks the transcription and rule, not authorship or priority.')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--scans',metavar='FOLDER')
    args=p.parse_args()
    test()
    if args.scans:scan_check(args.scans)
