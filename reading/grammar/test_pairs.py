"""Conditional tests for RSL f.79 no.43, without a lexicon or normalization.

These are post-discovery tests of editorial transcriptions. The opening-pair
hypothesis is an assumption under test, not an instruction read off the page.
Run from any directory with Python 3.10+ and assertions enabled.
"""
from collections import Counter
import csv
from itertools import permutations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
# Keep the historic letters. G and Ghe with upturn separate the two lists.
V = 'АЕИІОѢѠѴ'
C = {1648: 'БВГДЖЅЗКЛМНПРСТФХЦЧШЩѮѰѲ',
     1619: 'БВГҐДЖЅЗКЛМНПРСТФХЦЧШЩѮѰѲ'}
S = 'ЖЅЗЛМНРСЦЧШЩѮѰ'
F = {1648: 'ГЅФѮѰѲ', 1619: 'ҐЅФѮѰѲ'}
Y = 'ЪЬ'


def transcript():
    with (HERE.parent / 'signs.tsv').open(encoding='utf8') as f:
        signs = {r['address']: r['letter'] for r in csv.DictReader(f, delimiter='\t')}
    pairs = tuple(signs[f'5.{i}.U'] + signs[f'5.{i}.L'] for i in range(3, 8))
    rim = ''.join(signs[f'rim.{i}'] for i in (1, 2, 3))
    assert len(signs) == 13 and all(len(p) == 2 for p in pairs) and len(rim) == 3
    return pairs, rim


def targets(year):
    return ''.join(V[i-1] for i in (1, 6, 7)) + ''.join(C[year][i-1] for i in (3, 11))


def given_tail(text, year, ends):
    return (len(text) == 4 and text[0] in S and text[1] in V
            and text[2] in F[year] and text[3] in ends)


def byname(text, year):
    return (len(text) == 7 and text[0] == S[2] and text[1] in V
            and Counter(text[2:]) == Counter(targets(year)))


def fits(text, year, ends):
    # Two self-vowels in the first block, followed by the four roles.
    # The foreign consonant and the semivowel must be different occurrences.
    return (len(text) == 13 and all(x in V for x in text[:2])
            and given_tail(text[2:6], year, ends) and byname(text[6:], year))


def replace_one(text, year):
    # Try every substitution, without restricting it to a plausible visual variant.
    alphabet = V + C[year] + Y
    return [(i + 1, old, new) for i, old in enumerate(text) for new in alphabet
            if old != new and fits(text[:i] + new + text[i+1:], year, 'Ь')]


def omit_one(groups, check):
    # Set aside each whole pair in turn. No movement of the remaining letters.
    return [p for i, p in enumerate(groups) if check(p, ''.join(groups[:i] + groups[i+1:]))]


def main():
    pairs, rim = transcript()
    cells = ''.join(pairs)
    text = cells + rim
    first, second = text[:6], text[6:]
    print('Inputs', *pairs, '|', rim)
    print('Soft signs in the thirteen positions', text.count('Ь'))
    assert 'Ь' not in text
    for title, word in [('Given', first), ('Byname', second)]:
        print(title, 'self-vowels, consonants, semivowels, attached signs',
              *(''.join(c for c in word if c in group) or '-' for group in [V, C[1648], S, Y]))
    for year in (1619, 1648):
        target = S[2] + targets(year)
        exact = Counter(second) == Counter(target)
        distinct = set(second) == set(target)
        print(year, 'ordinal roles', target, 'six occurrences', exact, 'distinct types', distinct)
        assert not exact and distinct == (year == 1648)
        a = omit_one(pairs[:3], lambda p, tail: given_tail(tail, year, Y))
        b = omit_one(pairs[3:], lambda p, tail: Counter(tail + rim) == Counter(targets(year)))
        # The identity of each removed pair is NOT tested in omit_one.
        print('Pairs isolated by the residual classes alone', a, b)
        assert a == ['ИО'] and b == (['ЗА'] if year == 1648 else [])
        filled = [ch for ch in V + C[year] + Y if fits(text[:7]+ch+text[8:], year, Y)]
        print('Allowed letters directly below З if that cell is hidden', ''.join(filled) or '-')
        assert filled == (list(V) if year == 1648 else [])
        for strip in (rim, rim[::-1]):
            line = cells + strip
            changes = replace_one(line, year)
            print(strip, 'one-letter changes giving a thin ending and all pair roles', changes)
            assert changes == ([(6, 'Ъ', 'Ь')] if year == 1648 else [])
            assert not fits(line, year, 'Ь')
            assert fits(line, year, Y) == (year == 1648)
        # Deliberately give up both the table order and the orientation of each
        # pair, then also permit all six orders of the three rim letters.
        count = 0
        ok = set()
        strict = set()
        in_order = set()
        for order in permutations(pairs):
            for blocks in product(*[(p, p[::-1]) for p in order]):
                body = ''.join(blocks)
                for edge in permutations(rim):
                    line = body + ''.join(edge)
                    count += 1
                    if fits(line, year, Y):
                        ok.add(line)
                        if fits(line, year, 'Ь'):
                            strict.add(line)
                        if body == cells:
                            in_order.add(line)
        print('Preserving pair membership, requiring the thin yer', len(strict), 'of', count)
        print('Preserving pair membership, allowing either yer', len(ok), 'of', count)
        print('Restoring table order and orientation, either yer', len(in_order), 'of 6')
        assert not strict and len(in_order) == (6 if year == 1648 else 0)
        print('Cell strings before the rim', ' '.join(sorted({x[:10] for x in ok})) or '-')
        assert count == 23040
        assert len(ok) == (24 if year == 1648 else 0)
        if year == 1648:
            assert {s[:10] for s in ok} == {i + 'СИѲЪЗА' + j for i in ['ИО', 'ОИ'] for j in ['ѠН', 'НѠ']}
            assert {s[10:] for s in ok} == {''.join(r) for r in permutations(rim)}
    print('No name dictionary used. No image or grammatical interpretation verified by the count.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O or -OO')
    main()
