<p align="center">
  <a href="https://taza.ae/research/dubai-net-yields-2026/"><img src="img/cover.png" alt="Dubai net rental yields: 7.05% before the service charge, 5.85% after it. 659 buildings, 15,327 sales, 59,819 rental contracts. Dubai Land Department open data, latest 12 months of records." width="100%"></a>
</p>

# Dubai net rental yields

Open tables behind the Taza study **"Dubai net rental yields: what is left after the service charge"**. The tables cover the latest 12 months of records and are updated regularly; the period of the current edition is stated under [What is in the tables](#what-is-in-the-tables).

**[Read the study](https://taza.ae/research/dubai-net-yields-2026/)** · **[Open the map of Dubai homes](https://taza.ae/)** · [areas.csv](data/areas.csv) · [city.csv](data/city.csv) · [Method](METHOD.md)

Most yield figures quoted for Dubai are gross: a year's rent divided by the price. An owner also pays the building's
service charge every year. This dataset gives both figures, the yield before the charge and the yield after it, for 26
areas of Dubai and for the city, calculated by Taza from open records of the Dubai Land Department (DLD): registered
sales, registered rental contracts (Ejari) and the owners' association service-charge register.

## The figures in short

| | Before the charge (gross) | After the service charge |
|---|---|---|
| **All 659 buildings** | **7.05%** | **5.85%** |
| Studio | 7.84% | 6.63% |
| 1 bedroom | 6.96% | 5.71% |
| 2 bedrooms | 6.21% | 5.12% |
| 3 bedrooms | 5.52% | 4.65% |

- The figures stand on **15,327 registered sales** and **59,819 rental contracts**.
- The service charge takes **1.20 percentage points** of yield, or **16.4% of the rent**.
- **375** of the 659 buildings yield 7% or more before the charge and **87** after it.
- After the charge, Dubai Silicon Oasis is highest (7.01%) and Palm Jumeirah lowest (3.92%).
- The building matters more than the area: in Jumeirah Village Circle, 110 buildings range from 4.43% to 8.07%.

## By area

<p align="center"><img src="img/areas.png" alt="Rental yield of apartments in 26 areas of Dubai before and after the service charge. The same figures are in data/areas.csv." width="100%"></p>

## By size

<p align="center"><img src="img/sizes.png" alt="Rental yield by bedroom size before and after the service charge. The same figures are in data/city.csv." width="100%"></p>

## What is in the tables

| File | Rows | What a row is |
|---|---|---|
| [`data/city.csv`](data/city.csv) | 5 | All buildings together, and studio, 1, 2 and 3 bedrooms |
| [`data/areas.csv`](data/areas.csv) | 26 | A market area with 5 or more buildings and 100 or more rental contracts |

The figures of a single building are on its page on [taza.ae](https://taza.ae/); each area row links to the area's page.

Period: sales registered and rental contracts starting from 1 December 2025 to 30 November 2026.
DLD files as published on 1 December 2026; service-charge register as published on 22 September 2026.
The columns are described in [`DATA-DICTIONARY.md`](DATA-DICTIONARY.md).

```python
import pandas as pd
areas = pd.read_csv("https://raw.githubusercontent.com/taza-ae/dubai-net-rental-yields/main/data/areas.csv")
areas[["area", "gross_yield_pct", "net_yield_pct", "buildings"]].head()
```

## How the figures are made

Rent and price are matched inside one finished building for one bedroom size: the median price of 5 or more sales and the
median yearly rent of 5 or more contracts in the same 12 months. Net yield = (rent − service charge per sq ft × size of the
flat) ÷ price. Areas and the city are averages of those pairs weighted by the number of contracts.

The full method, with every rule, exclusion and known limit, is in [`METHOD.md`](METHOD.md).

**"Net" means after the service charge only.** Vacancy, letting and management fees, repairs, cooling billed by use,
insurance, mortgage interest and the cost of buying are not deducted. A landlord's return on a given flat is lower.

## Reuse and citation

The tables are Taza's derived figures, free to reuse under CC BY 4.0 with credit and a link to the study page.
See [`LICENSE.md`](LICENSE.md). They contain no rows of the registers themselves.

> Taza, "Dubai net rental yields, 12 months to 30 November 2026", December 2026,
> https://taza.ae/research/dubai-net-yields-2026/. Source of the records: Dubai Land Department open data.

## Notes

- The Dubai Land Department has not reviewed or endorsed these figures.
- Figures are information from public records, not investment, legal or tax advice and not a valuation.
- The building pages of taza.ae open on the current level of price and rent and can show a different yield for the same
  building; their "12-month average" switch gives the figure of these tables for the same period.
- Editions and corrections are listed in [`CHANGELOG.md`](CHANGELOG.md).
- Questions and corrections: [open an issue](https://github.com/taza-ae/dubai-net-rental-yields/issues/new/choose) or write to info@taza.ae

About Taza: [taza.ae](https://taza.ae/) is a free map of Dubai homes that shows registered prices, rents and yields for
each building, from official records.
