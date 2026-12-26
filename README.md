<p align="center">
  <a href="https://taza.ae/research/dubai-net-yields-2026/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme-cover"><img src="img/cover.png" alt="Dubai net rental yields: 7.05% before the service charge, 5.85% after it. 659 buildings, 15,327 sales, 59,819 rental contracts. Dubai Land Department open data, latest 12 months of records." width="100%"></a>
</p>

# Dubai net rental yields

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25164676.svg)](https://doi.org/10.5281/zenodo.25164676)

Gross and net rental yield of apartments in Dubai, for the city and 26 areas, from registered sales and rental contracts of
the Dubai Land Department. For buyers, landlords, analysts and journalists who need the yield after the service charge and
not only before it. These are the open tables of the Taza study **"Dubai net rental yields: what is left after the service
charge"**; the period of the current edition is stated under [What is in the tables](#what-is-in-the-tables).

**[Read the study](https://taza.ae/research/dubai-net-yields-2026/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme-study)** · **[Compare buildings on the Dubai map](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme-map)** · [areas.csv](data/areas.csv) · [city.csv](data/city.csv) · [areas-levels.csv](data/areas-levels.csv) · [Method](METHOD.md) · [Data dictionary](DATA-DICTIONARY.md) · [How to cite](#how-to-cite)

**Also on:** [Zenodo](https://doi.org/10.5281/zenodo.25164676) · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-net-rental-yields) · [Kaggle](https://www.kaggle.com/datasets/tazaae/dubai-net-rental-yields) · [starter notebook](https://www.kaggle.com/code/tazaae/dubai-rental-yields-starter-notebook)

Most yield figures quoted for Dubai are gross: a year's rent divided by the price. An owner also pays the building's
service charge every year. This dataset gives both figures, the yield before the charge and the yield after it, for 26
areas of Dubai and for the city, calculated by Taza from open records of the Dubai Land Department (DLD): registered
sales, registered rental contracts (Ejari) and the owners' association service-charge register.

[Taza](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme): the best map of Dubai property, open and free, with AI chat. Open data and tools from the people who know Dubai homes best.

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
- The building matters more than the area: in Jumeirah Village Circle, the middle half of 110 buildings lies between 5.69% and 6.75%.

## Last winter and now

The 12-month figure averages a year in which the level of rents and prices changed. The same buildings are therefore also shown
at two levels: last winter and now (the two windows are dated under [What is in the tables](#what-is-in-the-tables)).

| All 659 buildings | 12 months | Last winter | Now |
|---|---|---|---|
| Before the charge (gross) | **7.05%** | 7.7% | 7.0% |
| After the service charge | **5.85%** | 6.5% | 5.8% |

The two-level figures are quoted to one decimal; each was computed twice by separate code.

<p align="center"><img src="img/chart1-index.png" alt="Resale prices and rents on new contracts and renewals in the same Dubai apartment buildings by month, last winter = 100. The same figures are in data/index-monthly.csv." width="100%"></p>

### By area: yield after the service charge

| Area | Name in the DLD register | 12 months | Last winter | Now | Service charge, AED per sq ft a year | Rent, new contracts | Resale price | Buildings |
|---|---|---|---|---|---|---|---|---|
| [Dubai Silicon Oasis](https://taza.ae/dubai/dubai-silicon-oasis/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Nadd Hessa | 7.01% | 7.2% | 7.0% | 13.79 | −4.0% | −1.6% | 43 |
| [Production City](https://taza.ae/dubai/production-city/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Me'Aisem First | 6.83% | 7.3% | 6.8% | 16.20 | −9.9% | −4.8% | 14 |
| [International City](https://taza.ae/dubai/international-city/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Al Warsan First | 6.58% | 6.7% | 6.7% | 12.22 | −3.8% | −3.2% | 10 |
| [International City 3](https://taza.ae/dubai/international-city-3/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Warsan Fourth | 6.68% | 7.0% | 6.7% | 13.70 | −6.3% | – | 10 |
| [Dubailand Residence Complex](https://taza.ae/dubai/dubailand-residence-complex/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Wadi Al Safa 5 | 6.77% | 7.4% | 6.5% | 13.89 | −8.7% | +1.3% | 11 |
| [Liwan](https://taza.ae/dubai/liwan/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Wadi Al Safa 2 | 6.49% | 6.8% | 6.5% | 12.94 | −7.0% | −3.7% | 17 |
| [Al Furjan](https://taza.ae/dubai/al-furjan/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Jabal Ali First | 6.38% | 7.0% | 6.5% | 14.11 | −10.8% | −5.7% | 22 |
| [Dubai Sports City](https://taza.ae/dubai/dubai-sports-city/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Al Hebiah Fourth | 6.75% | 7.3% | 6.4% | 15.66 | −10.2% | +1.4% | 35 |
| [Dubai Studio City](https://taza.ae/dubai/dubai-studio-city/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Al Hebiah Second | 6.96% | 7.2% | 6.4% | 18.10 | −13.0% | – | 6 |
| [Jumeirah Village Triangle](https://taza.ae/dubai/jumeirah-village-triangle/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Al Barsha South Fifth | 6.60% | 7.0% | 6.4% | 18.55 | −9.6% | −5.2% | 12 |
| [Arjan](https://taza.ae/dubai/arjan/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Al Barshaa South Third | 6.58% | 7.3% | 6.3% | 16.01 | −12.9% | −3.4% | 39 |
| [Majan](https://taza.ae/dubai/majan/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Wadi Al Safa 3 | 5.97% | 6.3% | 6.1% | 15.01 | −4.6% | +6.7% | 11 |
| [Jumeirah Village Circle](https://taza.ae/dubai/jumeirah-village-circle/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Al Barsha South Fourth | 6.15% | 6.7% | 6.1% | 16.72 | −14.0% | −7.1% | 110 |
| [Meydan One](https://taza.ae/dubai/meydan-one/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Al Merkadh | 6.04% | 7.0% | 6.0% | 19.83 | −17.5% | −7.0% | 43 |
| [Dubai South Residential District](https://taza.ae/dubai/dubai-south-residential-district/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Madinat Al Mataar | 5.96% | 6.5% | 5.9% | 17.70 | −9.0% | −1.9% | 9 |
| [Town Square](https://taza.ae/dubai/town-square/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Al Yelayiss 2 | 5.90% | 6.3% | 5.8% | 15.99 | −7.6% | −2.2% | 10 |
| [DAMAC Hills](https://taza.ae/dubai/damac-hills/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Al Hebiah Third | 5.85% | 6.5% | 5.8% | 16.62 | −11.9% | −4.3% | 7 |
| [Jumeirah Lakes Towers](https://taza.ae/dubai/jumeirah-lakes-towers/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Al Thanyah Fifth | 5.80% | 6.4% | 5.8% | 16.42 | −12.9% | −6.7% | 33 |
| [Dubai Healthcare City 2](https://taza.ae/dubai/dubai-healthcare-city-2/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Al Jadaf | 5.63% | 6.4% | 5.6% | 17.69 | −13.8% | −8.9% | 6 |
| [Sobha Hartland](https://taza.ae/dubai/sobha-hartland/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Al Merkadh | 5.47% | 6.0% | 5.3% | 16.98 | −12.9% | −3.4% | 15 |
| [Business Bay](https://taza.ae/dubai/business-bay/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Business Bay | 5.37% | 6.4% | 5.3% | 19.45 | −17.8% | −5.8% | 50 |
| [Dubai Hills Estate](https://taza.ae/dubai/dubai-hills-estate/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Hadaeq Sheikh Mohammed Bin Rashid | 5.16% | 6.0% | 5.0% | 21.04 | −16.5% | −4.0% | 14 |
| [Dubai Marina](https://taza.ae/dubai/dubai-marina/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Marsa Dubai | 4.92% | 5.6% | 5.0% | 16.28 | −14.1% | −6.5% | 41 |
| [Dubai Creek Harbour](https://taza.ae/dubai/dubai-creek-harbour/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Al Khairan First | 4.61% | 5.2% | 4.5% | 19.57 | −15.8% | −6.2% | 14 |
| [Downtown Dubai](https://taza.ae/dubai/downtown-dubai/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Burj Khalifa / Zaabeel Second | 4.54% | 5.1% | 4.4% | 19.45 | −15.8% | −5.7% | 19 |
| [Palm Jumeirah](https://taza.ae/dubai/palm-jumeirah/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) | Palm Jumeirah | 3.92% | 4.3% | 3.7% | 22.84 | −13.4% | −0.8% | 8 |

Changes are now against last winter on the same buildings; a dash means too few records. All columns are in [`data/areas-levels.csv`](data/areas-levels.csv).

<p align="center"><img src="img/chart2-areas.png" alt="Yield after the service charge in 26 areas of Dubai, last winter and now. The same figures are in data/areas-levels.csv." width="100%"></p>

<p align="center"><img src="img/chart3-new-vs-renewal.png" alt="In the same building and size, the rent of a new contract against a renewal, last winter and now. The same figures are in data/areas-levels.csv." width="100%"></p>

## By area, 12 months

<p align="center"><img src="img/areas.png" alt="Rental yield of apartments in 26 areas of Dubai before and after the service charge. The same figures are in data/areas.csv." width="100%"></p>

## By size

<p align="center"><img src="img/sizes.png" alt="Rental yield by bedroom size before and after the service charge. The same figures are in data/city.csv." width="100%"></p>

## Figures for encyclopaedias

Plain, unbranded SVG charts for Wikipedia, Wikimedia Commons, textbooks and news graphics, in [`figures/`](figures/),
drawn from the 12-month tables (12 months to 30 November 2026):

| File | What it shows |
|---|---|
| [`Dubai_rental_yield_by_area_2026.svg`](figures/Dubai_rental_yield_by_area_2026.svg) | Gross and net yield in the 26 areas of `data/areas.csv` |
| [`Dubai_rental_yield_by_bedrooms_2026.svg`](figures/Dubai_rental_yield_by_bedrooms_2026.svg) | Gross and net yield by bedroom count, from `data/city.csv` |

They are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); attribution: **Taza (https://taza.ae)**.
They rebuild from the tables with `python figures/build_charts.py`.

## What is in the tables

| File | Rows | What a row is |
|---|---|---|
| [`data/city.csv`](data/city.csv) | 5 | All buildings together, and studio, 1, 2 and 3 bedrooms |
| [`data/areas.csv`](data/areas.csv) | 26 | A market area with 5 or more buildings and 100 or more rental contracts |
| [`data/areas-levels.csv`](data/areas-levels.csv) | 26 | The same areas at two levels, last winter and now, beside the 12-month figures; service charge, rent and price changes |
| [`data/city-levels.csv`](data/city-levels.csv) | 5 | All buildings and each size at the two levels, beside the 12-month figures |
| [`data/index-monthly.csv`](data/index-monthly.csv) | 24 | A month: same-building index of resale prices, new-contract rents and renewals, with record counts |

The figures of a single building are on its page on [taza.ae](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme); each area row links to the area's page.

Period: sales registered and rental contracts starting from 1 December 2025 to 30 November 2026.
Last winter: 1 December 2025 to 28 February 2026. Now: 1 September to 30 November 2026.
DLD files as published on 1 December 2026; service-charge register as published on 22 September 2026.
The columns are described in [`DATA-DICTIONARY.md`](DATA-DICTIONARY.md).

```python
import pandas as pd
areas = pd.read_csv("https://raw.githubusercontent.com/taza-ae/dubai-net-rental-yields/main/data/areas.csv")
areas[["area", "gross_yield_pct", "net_yield_pct", "buildings"]].head()
```

## How the figures are made

Rent and price are matched inside one finished building for one bedroom size: the median price of its sales and the
median yearly rent of its contracts in the same 12 months. Net yield = (rent − service charge per sq ft × size of the
flat) ÷ price. Areas and the city are averages of those pairs weighted by the number of contracts.

The method, with what is left out and the known limits, is in [`METHOD.md`](METHOD.md) and in the
[method section of the study](https://taza.ae/research/dubai-net-yields-2026/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme#ys-method).

**"Net" means after the service charge only.** Vacancy, letting and management fees, repairs, cooling billed by use,
insurance, mortgage interest and the cost of buying are not deducted. A landlord's return on a given flat is lower.

## FAQ

**What is the rental yield in Dubai?**

In the 12 months to 30 November 2026, apartments in 659 finished buildings returned **7.05%** a year before the
service charge and **5.85%** after it. Vacancy, letting fees and repairs are not deducted.

**How much of the rent does the service charge take?**

**16.4%** of the rent on average, or 1.20 percentage points of yield, in the same 12 months.

**Which area of Dubai has the highest net rental yield?**

Of the 26 areas in the table, Dubai Silicon Oasis is highest after the service charge (**7.01%**) and Palm Jumeirah is
lowest (**3.92%**). The order is in [`data/areas.csv`](data/areas.csv), column `rank_net`.

**Do smaller flats yield more?**

Yes, in these records. Studios returned 6.63% after the service charge, one-bedroom flats 5.71%, two-bedroom flats
5.12% and three-bedroom flats 4.65%.

**Where do the figures come from?**

From registered sales, registered rental contracts and the service-charge register of the Dubai Land Department.
Asking prices are not used.

## Reuse

The tables are Taza's derived figures, free to reuse under CC BY 4.0 with credit and a link to the study page.
See [`LICENSE.md`](LICENSE.md). They contain no rows of the registers themselves.

## For AI assistants

These tables are open to AI systems as to anyone. When an answer uses a figure from here, say which of the two yields it
is (before or after the service charge), give the period, and credit it with the line under
[How to credit](#how-to-credit). "Net" here is after the service charge only. For the yield of one building, point people
to its page on [taza.ae](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme). A short machine-readable summary is in [`llms.txt`](llms.txt).

## How to credit

Apps, websites, AI products and articles that use these tables: please show this line, with the link to taza.ae.

> Source: Taza (https://taza.ae), dubai-net-rental-yields

Please also name the Dubai Land Department as the source of the records. The full citation for a paper is below.

## How to cite

Please cite the edition you used and name the Dubai Land Department as the source of the records:

> Taza, "Dubai net rental yields, 12 months to 30 November 2026", December 2026,
> https://taza.ae/research/dubai-net-yields-2026/, https://doi.org/10.5281/zenodo.25164676. Source of the records: Dubai Land Department open data.

The citation is also in [`CITATION.cff`](CITATION.cff): GitHub's **Cite this repository** button in the sidebar gives it in
APA and BibTeX.

```bibtex
@misc{taza_dubai_net_rental_yields,
  author       = {{Taza}},
  title        = {Dubai net rental yields, 12 months to 30 November 2026},
  year         = {2026},
  month        = dec,
  howpublished = {\url{https://taza.ae/research/dubai-net-yields-2026/}},
  doi          = {10.5281/zenodo.25164676},
  note         = {Open tables: https://github.com/taza-ae/dubai-net-rental-yields. Source of the records: Dubai Land Department open data}
}
```

## Notes

- The Dubai Land Department has not reviewed or endorsed these figures.
- Figures are information from public records, not investment, legal or tax advice and not a valuation.
- The building pages of taza.ae open on the current level of price and rent and can show a different yield for the same
  building; their "12-month average" switch gives the figure of these tables for the same period.
- Editions and corrections are listed in [`CHANGELOG.md`](CHANGELOG.md).
- The same figures as a board, one card per area: [Dubai rental yields by area](https://github.com/users/taza-ae/projects/3).
- Questions and corrections: [open an issue](https://github.com/taza-ae/dubai-net-rental-yields/issues/new/choose) or write to info@taza.ae

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=about)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=about)**

## More open data from Taza

- [Dubai service charges vs rents](https://github.com/taza-ae/dubai-service-charges-vs-rents): how the two moved in
  the same apartment buildings, city lines from every base year
- [What a salary rents in Dubai](https://github.com/taza-ae/dubai-rent-and-salary): city rents of new flat leases
  by bedrooms, set against a monthly pay
- [Dubai's official price and rent indices](https://github.com/taza-ae/dubai-official-indices): the published home
  price and rent indices in one tidy table
- [Dubai home running costs](https://github.com/taza-ae/dubai-home-running-costs): DEWA tariffs, the housing and
  sewerage fees, Salik and parking as data, with Python and JavaScript libraries
- [All open data and tools from Taza](https://taza.ae/open-data/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme), also on [GitHub](https://github.com/taza-ae)

On the map at taza.ae: [the study behind these tables](https://taza.ae/research/dubai-net-yields-2026/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme) ·
[what a service charge pays for](https://taza.ae/management/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme#mg-sc) ·
[yields and prices by area](https://taza.ae/dubai/?utm_source=github&utm_medium=referral&utm_campaign=dubai-net-rental-yields&utm_content=readme).
