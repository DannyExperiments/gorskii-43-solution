# Reproducing the reading

Start by transcribing the [table and frame](manuscript/README.md) from opening 187. The [coordinate file](reading/signs.tsv) records letters and rectangles chosen by readers. A successful run establishes what follows from these inputs. It cannot authenticate the handwriting, establish priority or date the surviving paper.

## Offline replay

Run `python3 -B verify.py` from a fresh copy with Python 3.10 or newer. The default pass uses the standard library, reads files relative to the script and needs no network access. Leave Python assertions enabled. The program checks recorded file digests, dates, reading order, conditional grammatical tests, the calendar model, the viewer and both dictionary searches.

| Test | What the reader can check |
|---|---|
| [Coordinates](reading/signs.tsv) and [route](verification/route.py) | The addresses 5.3.U to 5.7.L mean band, column, upper or lower. The three remaining addresses count along the upper edge. Among 64 specified paths, 8 keep the day numbers ascending, 4 also pair adjacent keys and 1 takes each number immediately before its own key. [Output](verification/logs/route.txt) |
| [Calendar](exploration/review/dial_control.py) | Fit the earlier wheel to the 30 numbered keys. Of 1,680 alignments the best agrees at 28 positions. Omitting the controls at 1, 2 and 10 still predicts Ѣ, Ь and Ъ. [Output](verification/logs/dial_control.txt) |
| [Grammar](reading/grammar/test_pairs.py) | Try setting aside each complete pair within each word. Under the stated parsing the residual classes isolate ИО and ЗА in the Moscow ordering. The test compares 23,040 permutations for each edition. The grammatical clues alone cannot choose an order of the three border signs. [Output](reading/grammar/results.txt) |
| [Column-first search](verification/masked.py) | With three signs masked and then revealed, try all pair permutations and both strip directions. [Output](verification/logs/masked.txt) |
| [Word-first search](verification/word_first.py) | Independently start from the vocabulary and fit all five pairs and the upper strip to it. Reproduce all masked matches, including alternatives. [Output](verification/logs/word_first.txt) |

## The word experiment

Mask 5.5.L, 5.6.L and rim.1. The observed pairs are ИО, СИ, Ѳ?, З?, ѠН. The edge reads ?ГА. Lowercase the strings and map ѣ, ѡ, ѳ, і and ё to е, о, ф, и and е. A question mark can stand for one letter. At a word end it can also stand for a dropped historical sign. A visible final Ъ or Ь may likewise disappear in a modern lookup form.

The 844,800 layouts equal 120 orders × 32 flips × 2 directions × 11 gaps × 10 cuts. Each word occupies at least two written positions. In the output, a negative column number means a bottom-to-top pair. A direction of -1 reverses the upper strip. Gap 10 appends it. Cut 6 assigns the first six signs to the personal name.

| First comparison list | Second list | Masked matches | Masked matches in table order |
|---|---|---|---|
| 938 calendar strings | 3,064 headings | 1 | 1 |
| 938 calendar strings | 38,597 word types | 4 | 1 |
| 1,312 broader index strings | 3,064 headings | 1 | 1 |
| 1,312 broader index strings | 38,597 word types | 4 | 1 |

The extra layouts give Иосиф Рагозино and two routes to Иосиф Загайно. They require the strip inside the table sequence and the last pair upside down. With all three readings restored the first two rows yield one layout each. All lists and tests were chosen after discovery. Layout counts are conditional results, not probabilities.

## Reconstruct the inputs

The evidence package includes only strings that can match **one side** of at least one tested layout, ignoring the other side. The selection is applied before combining any names. The two experiments with and without masking yield 257,682 distinct patterns per side. Every complete match must pass both individual tests. The reduced files therefore preserve every possible match in these experiments. They do not support unrestricted dictionary claims.

The [rebuild program](verification/rebuild.py) runs on the full sources. It verifies four SHA-256 digests over sorted normalized one-word-per-line UTF-8 strings with a final newline, then compares each reduced output byte for byte with [the distributed data](verification/data/). The word-first search also compares the four full and reduced result sets. [Rebuild log](verification/logs/rebuild.txt).

| Source | All strings | Individually compatible |
|---|---:|---:|
| [Calendar](https://days.pravoslavie.ru/ABC/), 24 pages in group 7 | 938 | 37 |
| Same index, 76 pages across groups 5, 6 and 7 | 1,312 | 42 |
| Kuznetsov, uppercase line-initial Cyrillic headings followed by a colon | 3,064 | 62 |
| All distinct Cyrillic word forms in Kuznetsov | 38,597 | 512 |

Use [A. V. Kuznetsov, 2020](https://www.booksite.ru/fulltext/kuznez_al/text.pdf). Access varies by network. The original PDF has SHA-256 `a9b62f04c8890a007c9a6997b559441324afb22bd9c54665f682ab802e8e32f8`. Install Poppler’s `pdftotext`, which the script invokes with `-layout`. The program selects single-word Cyrillic anchor text of length 2 to 24 with fragment or name links. Changes to the calendar or PDF extraction may change the normalized hashes.

```sh
python3 -B verification/rebuild.py text.pdf --fetch-calendar
```

Alternatively pass `--calendar local_folder` containing the saved index as `index.html` and the numbered pages under their original filenames. No external files are downloaded by the default offline verification.

## Optional photograph checks

Install the dependencies in a suitable Python environment, then request the scans. Ten full openings total about 65 MiB. The program verifies each before saving it in the ignored manuscript image directory. It never overwrites an existing file. If the source images are already present, omit `--fetch`.

```sh
python3 -m pip install -r verification/requirements.txt
python3 -B manuscript/check_sources.py --fetch --pixels
```

[Signs](exploration/review/signs.py) compares the candidate marks to 21 controls across 26 parameter settings. [Ink](exploration/review/ink_control.py) measures the projections and gaps under several red ink thresholds. Compare the [settings](verification/logs/signs.txt) and [measurements](verification/logs/ink_control.txt). These share one source image. The tests use coordinates selected after visual inspection.

## Rebuild the illustrations

The seven-page PDF is typeset from a single Python file. ReportLab 4.4.9 and the Noto Serif Regular, Bold and Italic and Noto Sans Regular and Bold TrueType files were used. Set `NOTO_DIR` to the font directory if needed. The paper program accepts a destination filename so the distributed file can remain untouched.

```sh
python3 -m pip install reportlab==4.4.9
python3 -B paper/manuscript.py rebuilt.pdf
python3 -B visualization/build.py
```

The viewer and SVG use only the transcription and scan manifest. To inspect the original online choose **View library image**. To check a saved copy, select the 4288 × 2848 JPEG of opening 187. The file stays in the browser. The [bibliography](paper/references.bib) identifies the published sources.
