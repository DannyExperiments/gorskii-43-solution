# How strong is the priority claim?

**Moderate confidence.** To our knowledge, this is the first reported solution of both names in Gorskii 43. We found no earlier published decipherment of this particular inscription in the sources examined through 12 December 2026. We welcome earlier readings with a shelfmark and a page reference.

This audit separates the **date of the challenge** from the **history of attempts to solve it**. The colophon dates its text to June 1654. As of this review, that makes the riddle 372 years old. It gives us no record of what every previous reader knew.

## Positive evidence of an open question

| Source | What it establishes |
|---|---|
| N. V. Butskikh, *Древнерусская криптография* (2024), [pp. 314-315](https://archive.org/details/2024_20251114/page/n305/mode/1up), [register p. 368](https://archive.org/details/2024_20251114/page/n391/mode/1up) | The register explicitly marks **XVII.29** «не расшифрована» (undeciphered). The nearby XVII.30 involves a Joseph and a different calendar in the Bolshakov collection, fond 37, no. 38. |
| [Andrew Beling, 7 December 2026](https://github.com/dbourdeau/cyphersolver/pull/1423) | Beling and his AI collaborators established the June 1654 date. Their note left the two names open. |
| [Cyphersolver, entry 3926](https://cyphersolver.com/solve/3926.html) | The entry asked for the monk’s two names when checked on 12 December 2026. This is the same line of research as Beling’s note. Our work has no endorsement from the catalogue. |

## What we searched

- The nineteenth-century [Academy catalogue, fond 172, box 62, no. 3](https://lib-fond.ru/lib-rgb/172/f-172-k-62-3/), opening 173, left, lists the volume. L. V. Tiganova’s 1966 inventory, printed p. 16, and the [library item page](https://lib-fond.ru/lib-rgb/79/f79-43/) describe material, diagrams and provenance. We found no recovery of the two names there.
- M. N. Speranskii’s [1929 survey](https://archive.org/details/1929_20241229) received an OCR search and targeted visual inspection. Page 103 n. 6 concerns a Kazan calendar. Page 117 concerns Макарей. Pages 122-124 cover other letter-class riddles including the *Life of Nikon*. These comparisons establish a tradition of grammatical clues.
- To repeat that screen, download the volume’s [OCR file ending in _djvu.xml](https://archive.org/download/1929_20241229/) and run `python3 audits/speranskii.py FILE`. The [results](speranskii-hits.txt) use one-based PDF numbers. Searches included Горск, Заон, За[оѡ]н[еѣ]г, Онег and variants of Joseph. No byname hit appeared. OCR in this volume is unreliable.
- We looked for a named writer of this specific text as well as for an explicit decipherment. The name dictionaries confirm the existence of Заонега as a byname. They identify other men. The date 1680 belongs to a separate printed work bound into the same volume.

## Limits

The modern reports rely on related evidence. The audit cannot rule out an unpublished solution, an uncatalogued parallel copy, an alternate shelfmark, a print-only article, or an overlooked entry in a monastic catalogue. A securely dated earlier solution would change the priority claim while leaving the reading testable on its own merits.
