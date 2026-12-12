"""A structural check on the 30 numbered red letters of Gorskii 43, f. 79v.

Use only the numbered cells to fit the rule. This is a retrospective pattern
check, not an independently documented algorithm for finding the new moon.
Input is a human transcription of DSC_5042, left. The 35-key cycle is also
used in the Easter table on f. 123v. Final yus signs are position labels.
"""
from collections import Counter

KEYS = "абвгдежѕзиіклмнопрстуфхѿцчшщъыьѣюѧѫ"
OBS = "ѣьоатдц" "ѿзълюрп" "бѳечіиы" "нѧсгпхѕ" "шк"
assert len(set(KEYS)) == len(KEYS) == 35
assert len(OBS) == 30


def shift(key, distance):
    return KEYS[(KEYS.index(key) + distance) % len(KEYS)]


def compare():
    # Consider every positive lag with at least 15 comparisons. Count
    # a glyph outside the key inventory as a nonmatch in every case.
    fits = sorted(((sum(u in KEYS and shift(u, step) == v
                        for u, v in zip(OBS, OBS[lag:])), lag, step)
                   for lag in range(1, 16) for step in range(-17, 18)),
                  reverse=True)
    print("Most transitions matched (matches, lag, shift)", fits[:5])
    assert fits[0] == (21, 6, -7) and fits[1][0] < 21
    _, lag, step = fits[0]
    # Do not propagate an exceptional sign through later predictions.
    forward = ''.join(shift(OBS[i % lag], step * (i // lag)) for i in range(35))
    diff = [(j, obs, pred) for j, (obs, pred) in
            enumerate(zip(OBS, forward), 1) if obs != pred]
    print("First six inputs", OBS[:6])
    print("Mismatches (number, observed, predicted)", diff)
    assert diff == [(16, "ѳ", "ф"), (26, "п", "в")]
    print("Predictions after the first six", len(OBS) - lag - len(diff), "of 24")
    # A separate robustness check within the same data. For each column
    # in six-position order, reconstruct its initial sign by majority vote
    # among the other four, undoing the displacement before the vote.
    for i, pred in enumerate(forward[:30]):
        votes = Counter(shift(OBS[j], ((i - j) // lag) * step)
                        for j in range(i % lag, 30, lag)
                        if i != j and OBS[j] in KEYS)
        assert votes[pred] >= 3
    print("Simple continuation past 30", forward[30:])
    for row, expected in (("исѳзѡ", 0), ("оиъан", 1), ("оиълн", 0)):
        hits = sum(u == v for u, v in zip(row, forward[30:]))
        print(row, hits, "of 5 in the same positions")
        assert hits == expected


if __name__ == "__main__":
    compare()
