# Source notes — inventory

Originals live in `~/Documents/Old Documents/CS229/` (≈15 GB, mostly duplicates).
Unique content = **473 handwritten pages** in five notebooks (474 page images; `x001` duplicates `c146`).

| Set id | Original | Pages | Medium | Page ids |
|---|---|---|---|---|
| `classical` | `Classical_ML/IMG_2075…IMG_2224.JPG` (no IMG_2174) | 149 | phone photos of a spiral notebook | `c001`–`c149` (`cNNN_IMG_XXXX.jpg`) |
| `extra` | `iCloud Photos.zip → IMG_2068.JPG` (only in the zip) | 1 | an earlier photo (2025-03-20) of the **same PCA page as `c146` / IMG_2221** — not unique content | `x001_IMG_2068.jpg` |
| `deep` | `DeepLearning/deep_learning/IMG_2681…IMG_2757.JPG` | 77 | phone photos of a second notebook | `d001`–`d077` (`dNNN_IMG_XXXX.jpg`) |
| `raschka` | `Classical ML - Sabatian Rascals.pdf` | 71 | iPad notebook export (slide screenshots + handwriting) | `r001`–`r071` (PDF page = number) |
| `mlsd` | `ML Sys Design.pdf` | 131 | iPad notebook export | `s001`–`s131` (PDF page = number) |
| `charrnn` | `Sequence Generation With Words- Character RNN.pdf` | 45 | iPad notebook export | `n001`–`n045` (PDF page = number) |

Page 1 of each iPad PDF is the notebook cover.

## Duplicates (no unique content)

- `Classical_ML_Notes.pdf` = the 149 `Classical_ML` photos (ReportLab).
- `Deep_Learning_Notes.pdf` (top level and in `DeepLearning/`, byte-identical) = the 77 `deep_learning` photos.
- `classical_ml.pdf` (220 pp) = `Classical ML - Sabatian Rascals.pdf` + `Classical_ML_Notes.pdf` (PyPDF2 merge).
- `deep_ml.pdf` (122 pp) = `Sequence Generation…Character RNN.pdf` + `Deep_Learning_Notes.pdf`.
- `iCloud Photos.zip` = the `Classical_ML` photos **plus `IMG_2068.JPG`**; `iCloud Photos (1).zip` = the `deep_learning` photos.

## Regenerating page images

`source-notes/pages/` is git-ignored (≈250 MB). Rebuild with `tools/prep_pages.swift`:

```bash
swiftc -O tools/prep_pages.swift -o /tmp/prep_pages
/tmp/prep_pages img 1600 source-notes/pages/classical c ~/Documents/Old\ Documents/CS229/Classical_ML/*.JPG
/tmp/prep_pages pdf 1700 source-notes/pages/mlsd s ~/Documents/Old\ Documents/CS229/ML\ Sys\ Design.pdf
```

`img` mode applies EXIF orientation; `pdf` mode also writes each page's OCR text layer to `<id>.ocr.txt`.

## Transcripts

`transcripts/<set>/<first>-<last>.md` plus `.index.tsv`, written per `TRANSCRIPTION_GUIDE.md`.
