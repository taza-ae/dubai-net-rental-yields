# Editions and releases

An edition is named after the month it is published in (2026.12) and covers 12 months of records. Its figures are not
changed afterwards. A release has a number (v1.0.3) and is what GitHub, Zenodo, Hugging Face and Kaggle carry. The figures of all
releases below are the figures of edition 2026.12; the tag `2026.12` marks its first day, before the two-level tables.

## 2026.12 (v1.0.3), 24 December 2026

No change in the figures.

- One numbering: `CITATION.cff`, this list and the release carry the same number, and a check on every push keeps them
  equal.
- Corrected: `METHOD.md` said that the service-charge register has no
  common number with the sales register and that the join cannot be remade mechanically. Part of its entries carry a
  project id that leads to a project number through the DLD `projects` file. `METHOD.md` and the README also no longer
  say that every rule is listed there or on taza.ae/research/: the main ones are.
- Added: README FAQ, credit line, notes for AI assistants, `llms.txt`
  and `NOTICE`.
- Added: `figures/`, two SVG charts of the 12-month tables (gross and net
  yield by area and by bedroom count), plain and unbranded for encyclopaedias, CC BY 4.0, and `figures/build_charts.py`.
- Added: checks that the tables agree with themselves, with each other and with the README (`tools/check.py`), and a check
  of the links.

## 2026.12 (v1.0.0, v1.0.1 and v1.0.2), 13 December 2026

Three releases of the same files, made while the archive on Zenodo was being set up. The figures are those of 12 December;
new are the data dictionary, "How to cite" and the links to the method.

## 2026.12, 12 December 2026

- First edition. Period: 1 December 2025 to 30 November 2026.
- Dubai Land Department files as published on 1 December 2026; service-charge register as published on 22 September 2026.
- `data/city.csv` (5 rows) and `data/areas.csv` (26 areas), method and data dictionary.
- Added the same day, with no change to the 12-month figures: `data/areas-levels.csv`, `data/city-levels.csv` and `data/index-monthly.csv` show the same buildings at two levels (last winter: 1 December 2025 to 28 February 2026; now: 1 September to 30 November 2026) beside the 12-month figures, with three charts.
