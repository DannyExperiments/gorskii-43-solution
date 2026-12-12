"""Cross-check the three-sign search by starting with words, not paths.

The patterns below record the visible parts of the groups directly from
folio 79v, after folding spelling. A dot hides the sign under Ѳ, the sign
under З or the first border letter. No grammatical clue or expected name
is used to generate results. Run with Python 3.10+.
"""
from collections import Counter, defaultdict
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
PAIRS = {3: 'ио', 4: 'си', 5: 'ф.', 6: 'з.', 7: 'он'}
EDGE = '.га'
KNOWN = Counter((''.join(PAIRS.values()) + EDGE).replace('.', ''))
LENGTH = 2 * len(PAIRS) + len(EDGE)
GAPS = LENGTH - sum(KNOWN.values())


def forms(bank):
    # A # can match only a hidden sign. It accounts for a historic final
    # sign with no corresponding letter in the modern comparison string.
    for word in bank:
        for ending in ('', '#'):
            value = word + ending
            if 2 <= len(value) <= LENGTH - 2 and sum((Counter(value) - KNOWN).values()) <= GAPS:
                yield value, word


def tile(text, columns):
    """Consume the first two letters with one unused column in either direction."""
    if not text:
        assert not columns
        yield ()
        return
    for col in columns:
        for direction in (1, -1):
            if re.fullmatch(PAIRS[col][::direction], text[:2]):
                for rest in tile(text[2:], columns - {col}):
                    yield (col * direction,) + rest


def check(names, bank):
    groups = defaultdict(list)
    for value, word in forms(bank):
        groups[len(value)].append((value, word, Counter(value)))
    hits = []
    for first, name in forms(names):
        remaining = KNOWN - Counter(first)
        for second, other, counts in groups[LENGTH - len(first)]:
            if not remaining <= counts:
                continue
            text = first + second
            for direction in (1, -1):
                # A lookahead permits overlapping placements, even across the cut.
                for match in re.finditer('(?=' + EDGE[::direction] + ')', text):
                    j = match.start()
                    body = text[:j] + text[j + len(EDGE):]
                    for cols in tile(body, set(PAIRS)):
                        hits.append((cols, direction, j, len(first), name, other))
    return sorted(hits)


def main():
    def strings(path):
        return set(path.read_text(encoding='utf8').splitlines())

    for label,n in [('calendar',37),('broader',42)]:
        names = strings(HERE / 'data' / (label + '.txt'))
        assert len(names)==n and GAPS==3
        for filename, expected in [('headings.txt',62),('words.txt',512)]:
            bank = strings(HERE / 'data' / filename)
            assert len(bank)==expected
            print(label,filename)
            for hit in check(names,bank):
                print(*hit)

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    main()
