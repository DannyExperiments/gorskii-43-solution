"""Retrospective word-list check of f. 79v, with three readings withheld.

Run with Python 3.10+ from any directory. The only inscription input is
reading/signs.tsv. A coordinate identifies a cell, never the search order.
No dependency on the earlier route, grammar or dictionary search code.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'verification/data'
FOLD = str.maketrans('ѣѡѳіё', 'еофие')
HIDDEN = ('5.5.L', '5.6.L', 'rim.1')


def fold(word):
    return word.lower().translate(FOLD)


def blocks(omit):
    with (ROOT / 'reading/signs.tsv').open(encoding='utf8') as f:
        signs = {row['address']: row['letter'] for row in csv.DictReader(f, delimiter='\t')}
    assert len(signs) == 13 and all(a in signs for a in omit)
    # Mask the selected cells before folding historic spelling or looking up words.
    def get(address):
        return '?' if address in omit else fold(signs[address])
    pairs = tuple(get(f'5.{col}.U') + get(f'5.{col}.L') for col in range(3, 8))
    edge = ''.join(get('rim.' + str(i)) for i in (1, 2, 3))
    return pairs, edge


def make_lookup(words):
    """A ? represents one letter. A final ? can also stand for a dropped yer."""
    lengths, index = defaultdict(set), defaultdict(set)
    for word in words:
        lengths[len(word)].add(word)
        for i, char in enumerate(word):
            index[len(word), i, char].add(word)

    @lru_cache(None)
    def literal(pattern):
        if '?' not in pattern:
            return {pattern} if pattern in words else set()
        keys = [index[len(pattern), i, c] for i, c in enumerate(pattern) if c != '?']
        return set.intersection(*keys) if keys else lengths[len(pattern)]

    @lru_cache(None)
    def find(pattern):
        exact = literal(pattern)
        if pattern[-1] in 'ъь?':
            return exact | literal(pattern[:-1])
        return exact
    return find


def check(pairs, edge, first, second, fixed=False):
    # A hit records a physical path, a cut and a modern word pair. Two ways
    # of spelling the same word-final yer do not count as two modern names.
    hits = []
    trials = 0
    orders = [tuple(range(5))] if fixed else permutations(range(5))
    for order in orders:
        for flips in ([(1,)*5] if fixed else product((1, -1), repeat=5)):
            body = ''.join(pairs[i][::step] for i, step in zip(order, flips))
            for direction in (1, -1):
                for gap in range(11):
                    row = body[:gap] + edge[::direction] + body[gap:]
                    for cut in range(2, 12):
                        trials += 1
                        a = first(row[:cut])
                        if not a:
                            continue
                        for given, byname in product(sorted(a), sorted(second(row[cut:]))):
                            path = tuple((i+3)*step for i, step in zip(order, flips))
                            hits.append((path, direction, gap, cut, given, byname))
    assert trials == (220 if fixed else 844800)
    return trials, hits


def read(filename):
    return Path(filename).read_text(encoding='utf8').splitlines()


def main():
    names = set(read(DATA / 'calendar.txt'))
    heads, words = (set(read(DATA / name)) for name in ('headings.txt', 'words.txt'))
    assert (len(names), len(heads), len(words)) == (37, 62, 512)
    given, headings, all_words = map(make_lookup, (names, heads, words))
    # Expected values are regression checks only. They never filter the search.
    solution = ((3, 4, 5, 6, 7), 1, 10, 6, 'иосиф', 'заонега')
    print('Individually compatible calendar strings', len(names), 'headings', len(heads), 'running word types', len(words))
    print('Hit: signed columns (minus = flipped), edge direction, insertion point, cut, words')
    for mask, label, bank, fixed in (
        (HIDDEN, 'headings', headings, False),
        (HIDDEN, 'all tokens', all_words, False),
        (HIDDEN, 'all tokens', all_words, True),
        ((), 'headings', headings, False),
        ((), 'all tokens', all_words, False),
    ):
        pairs, edge = blocks(mask)
        print('Input', *pairs, '|', edge, '|', label, '|', 'table order' if fixed else 'all pair orders')
        n, hits = check(pairs, edge, given, bank, fixed)
        print('Trials', n, 'hits', len(hits))
        for hit in hits:
            print(*hit)
        if mask and bank is all_words and not fixed:
            assert len(hits) == 4 and solution in hits
        else:
            assert hits == [solution]
    print('Counts concern supplied transcriptions and finite vocabularies.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    main()
