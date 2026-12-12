# The Red Letters of Gorskii 43

[![Reproducible checks](assets/verification.svg)](REPRODUCIBILITY.md)
[![Zenodo version DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25131807.svg)](https://doi.org/10.5281/zenodo.25131807)

**Иосиф Заонега · Iosif (Joseph) Zaonega.** A monk writing a calendar dated June 1654 asks the reader to find his name in red writing. He gives separate clues for his personal name and byname. We read **Иосиѳъ Заѡнѣга** on folio 79v of the [Russian State Library, A. V. Gorskii collection, fond 79, no. 43](https://lib-fond.ru/lib-rgb/79/f79-43/). The thirteen signs answer both parts of his riddle.

[**Illustrated paper**](paper/manuscript.pdf) · [Manuscript guide](manuscript/README.md) · [Русский текст](reading/RU.md) · [Check the result](REPRODUCIBILITY.md) · [Prior work](audits/NOVELTY.md)

![Reading the last five unnumbered pairs and three upright border letters](assets/reading.svg)

## Read the inscription

1. Open [the library images](manuscript/README.md) at **187, left**. The black day numbers stop at 30. The next five positions contain a red letter above a second red letter.
2. Read down each pair before moving right. The first three give **ИО · СИ · ѲЪ**. The next two give **ЗА · ѠН**.
3. Read the three upright signs on the top border from left to right, **Ѣ · Г · А**. They complete the byname **Заѡнѣга**.

The diagram is a reconstruction. Download [the self-contained reader](visualization/explorer.html) and open it in a browser to follow all six groups. You can reverse the border, read across the rows, hide the three hardest signs or compare the lettering with the library photograph. [Every coordinate](reading/signs.tsv) refers to the unmarked original.

## Why this reading

The number above each key establishes a natural unit before we consult the name lists. One of 64 [regular reading orders](verification/logs/route.txt) preserves ascending days and places each number immediately before its key. The move to the frame is inferred. The edge supplies the missing letters Ѣ and Г as well as the second А.

The 1648 Moscow grammar yields six distinct byname letters, З А Ѣ Ѡ Г Н. All six occur in Заѡнѣга. The alternative Онега leaves ЗА unused. Historical dictionaries attest the complete byname in records dated [1641](https://archive.org/details/2001_20230423/page/149/mode/1up) and 1677-79. Those records concern other people.

The photograph supports **Ъ** at the end of Иосиѳъ. A literal reading of the grammar clue points to **Ь**. The [Codex Suprasliensis, f. 183r](https://suprasliensis.obdurodon.org/pages/supr183r.html) uses both endings for the same biblical Joseph in consecutive lines. We preserve the written Ъ. The discrepancy has no established cause. Page 5 of the paper explains how to check it.

## Verification

Run the offline checks with Python 3.10 or later.

```sh
python3 -B verify.py
```

The [masked search](verification/masked.py) covers 844,800 layouts without prescribing the word break. With three signs hidden, one layout matches the 938 calendar strings and 3,064 dictionary headings. Three alternatives appear among 38,597 running word types. Each reverses the final pair and puts the border inside the table sequence. The [second implementation](verification/word_first.py) starts with words and recovers all the same matches.

These are retrospective tests using transcribed letters. [Rebuild the comparison data and check the photographs](REPRODUCIBILITY.md) to evaluate the inputs.

## Priority and credit

To our knowledge, this is the first reported solution of both names. N. V. Butskikh [listed entry XVII.29 as undeciphered in 2024](https://archive.org/details/2024_20251114/page/n391/mode/1up). [Andrew Beling](https://github.com/dbourdeau/cyphersolver/pull/1423) established the June 1654 date. [Catalogue entry 3926](https://cyphersolver.com/solve/3926.html) still asked for both names on 12 December 2026. The [priority review](audits/NOVELTY.md) explains why we have moderate confidence in novelty. The age of the challenge is documented. Its full history of readership is unknown.

DannyExperiments directed the research. OpenAI Codex conducted the decipherment and prepared the paper, diagrams and checks. Two other AI readers examined the identified folio. The preprint has not undergone specialist peer review.

## Citation

DannyExperiments (2026). *The Red Letters of Gorskii 43 — A Complete Solution to the Name Riddle of June 1654*. Research preprint, version 1.0.0.

[DOI 10.5281/zenodo.25131807](https://doi.org/10.5281/zenodo.25131807) · [Zenodo record](https://zenodo.org/records/25131807) · [GitHub release v1.0.0](https://github.com/DannyExperiments/gorskii-43-solution/releases/tag/v1.0.0)

[Source code for the paper](paper/manuscript.py) · [References](paper/references.bib) · [Citation metadata](CITATION.cff) · [Research disclosure](AI_DISCLOSURE.md) · [License status](LICENSE_STATUS.md)
