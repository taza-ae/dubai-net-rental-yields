# Editions and releases

An edition is named after the month it is published in (2026.12) and covers 12 months of records. Its figures are not
changed afterwards. A release has a number (v1.0.3) and is what GitHub, Zenodo, Hugging Face and Kaggle carry. The figures of all
releases below are the figures of edition 2026.12; the tag `2026.12` marks its first day, before the two-level tables.

## 2026.12 (v1.0.5), 24 December 2026

No change in the tables.

- `METHOD.md` is shorter: it describes the method in general terms. Sources, definitions, what "net" means, what is left out,
  the period and the known limits stay.
- The README gives the spread of buildings inside Jumeirah Village Circle as the middle half instead of the lowest and highest one.
- The data dictionary and the edition cards use the same wording as the method.

## 2026.12 (v1.0.4), 24 December 2026

`data/areas.csv` no longer gives the lowest and the highest building of an area, since each of those was the figure of one
building. No yield, rank, price or rent changed.

- `service_charge_min_aed_sqft` and `service_charge_max_aed_sqft` are replaced by `service_charge_p25_aed_sqft` and
  `service_charge_p75_aed_sqft`, the middle half of the area's buildings, as in `data/areas-levels.csv`.
- `building_net_min_pct` and `building_net_max_pct` are gone; the quarters and the median stay.

## 2026.12 (v1.0.3), 24 December 2026

No change in the figures.

- One numbering: `CITATION.cff`, this list and the release carry the same number, and a check on every push keeps them
  equal.
- Corrected: `METHOD.md` said that the join of the service charges cannot be remade mechanically. That was too strong, and
  the sentence is gone. `METHOD.md` and the README also no longer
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
