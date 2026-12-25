<!--hf-->
<p align="center"><a href="https://taza.ae/research/dubai-net-yields-2026/"><img src="img/cover.png" alt="Dubai net rental yields: what is left after the service charge. By area and for the city, updated regularly. Taza research, open tables." width="100%"></a></p>

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25164676.svg)](https://doi.org/10.5281/zenodo.25164676)
<!--/hf-->

# Dubai net rental yields

Rental yield of apartments in Dubai **before and after the building service charge**, for the city and for {{ROWS:data/areas.csv}} of its
areas. Calculated by [Taza](https://taza.ae/) from open records of the Dubai Land Department (DLD): registered sales,
registered rental contracts (Ejari) and the owners' association service-charge register.

**[Read the study](https://taza.ae/research/dubai-net-yields-2026/)** · **[Map of Dubai home prices and rents](https://taza.ae/)** ·
[GitHub]({{GITHUB_URL}}) · [DOI 10.5281/zenodo.25164676](https://doi.org/10.5281/zenodo.25164676) ·
<!--hf-->[Kaggle edition](https://www.kaggle.com/datasets/{{KAGGLE_ID}}/dubai-net-rental-yields)<!--/hf--><!--kaggle-->[Hugging Face edition](https://huggingface.co/datasets/{{HF_ID}}/dubai-net-rental-yields)<!--/kaggle-->

Most yield figures quoted for Dubai are gross: a year's rent divided by the price. An owner also pays the building's
service charge every year. These tables give both figures.

- **Gross yield** = median yearly rent ÷ median price, in one building and one bedroom size.
- **Net yield** = (rent − service charge per sq ft × size of the flat) ÷ price. *After the service charge only*: vacancy,
  fees, repairs, insurance, mortgage interest and buying costs are not deducted.

## This edition

Period of the records: **{{FIRST:data/city.csv:period}}**. Synced from GitHub release
[{{REF}}]({{RELEASE_URL}}); the history of editions is in `CHANGELOG.md`.

{{TABLE:data/city.csv:scope=Size,gross_yield_pct=Before the charge (gross) %,net_yield_pct=After the service charge %,buildings=Buildings,rental_contracts=Rental contracts}}

<!--hf-->
<p align="center"><img src="img/chart2-areas.png" alt="Yield after the service charge by area of Dubai, last winter and now. The same figures are in data/areas-levels.csv." width="100%"></p>
<!--/hf-->

## Files

| File | Rows | What a row is |
|---|---|---|
| `data/areas.csv` | {{ROWS:data/areas.csv}} | A market area with 5 or more buildings and 100 or more rental contracts: gross and net yield, service charge, price and rent per sq ft, sample sizes, spread among the area's buildings |
| `data/city.csv` | {{ROWS:data/city.csv}} | All buildings together, and studio, 1, 2 and 3 bedrooms |
| `data/areas-levels.csv` | {{ROWS:data/areas-levels.csv}} | The same areas at two levels, last winter and now, beside the 12-month figures; changes in rent and price |
| `data/city-levels.csv` | {{ROWS:data/city-levels.csv}} | The city and each size at the two levels |
| `data/index-monthly.csv` | {{ROWS:data/index-monthly.csv}} | A month: same-building index of resale prices, new-contract rents and renewals |

Every column is described in `DATA-DICTIONARY.md`; the method is in `METHOD.md`. Money is in AED,
areas in square feet, yields in percent a year. Figures of single buildings are not in these tables; they are on each
building's page on [taza.ae](https://taza.ae/), and each area row links to its area page.

## Load it

<!--hf-->
```python
from datasets import load_dataset

areas = load_dataset("{{HF_ID}}/dubai-net-rental-yields", "areas", split="train").to_pandas()
areas.sort_values("net_yield_pct", ascending=False)[["area", "gross_yield_pct", "net_yield_pct", "buildings"]]
```

Or with pandas only: `pd.read_csv("hf://datasets/{{HF_ID}}/dubai-net-rental-yields/data/areas.csv")`.
Tables (configs): `areas` (default), `city`, `areas_levels`, `city_levels`, `index_monthly`.
<!--/hf-->
<!--kaggle-->
```python
import pandas as pd
areas = pd.read_csv("/kaggle/input/dubai-net-rental-yields/areas.csv")
areas.sort_values("net_yield_pct", ascending=False)[["area", "gross_yield_pct", "net_yield_pct", "buildings"]]
```

A starter notebook with charts is in the **Code** tab. Outside Kaggle:
`kagglehub.dataset_download("{{KAGGLE_ID}}/dubai-net-rental-yields")`.
<!--/kaggle-->

## Where the figures come from

| Records | Publisher | Where |
|---|---|---|
| Registered sales (`transactions`) | Dubai Land Department | [Dubai Data portal](https://data.dubai/), [DLD open data](https://dubailand.gov.ae/en/open-data/real-estate-data/) |
| Rental contracts, Ejari (`rent_contracts`) | Dubai Land Department | same |
| Owners' association service charges | Dubai Land Department | [Dubai Data portal](https://data.dubai/en/l/466633) |
| Projects, buildings, units (finished or not) | Dubai Land Department | Dubai Data portal |

Rent and price are matched inside one finished building for one bedroom size (medians of the sales and of the
rental contracts of the same 12 months). Areas and the city are averages of those pairs weighted by the number of contracts.
The file dates of each edition are in `CHANGELOG.md` and `METHOD.md`. The tables hold **derived aggregates by area and
for the city only, and no rows of the registers**. A plain field guide to the DLD files themselves:
[dubai-open-property-data](https://github.com/taza-ae/dubai-open-property-data).

Known limits, in short: net is after the service charge only; buildings without a service charge on record are left
out; rents are mostly new contracts, so an owner with a sitting tenant earns less; floor, view and condition are not in
the register. All eight limits are in `METHOD.md`, section 7.

## FAQ

**What is the rental yield in Dubai?**

In the 12 months to 30 November 2026, apartments in 659 finished buildings returned **7.05%** a year before the
service charge and **5.85%** after it. Vacancy, letting fees and repairs are not deducted.

**How much of the rent does the service charge take?**

**16.4%** of the rent on average, or 1.20 percentage points of yield, in the same 12 months.

**Which area of Dubai has the highest net rental yield?**

Of the 26 areas in the table, Dubai Silicon Oasis is highest after the service charge (**7.01%**) and Palm Jumeirah is
lowest (**3.92%**). The order is in [`data/areas.csv`](https://github.com/taza-ae/dubai-net-rental-yields/blob/main/data/areas.csv), column `rank_net`.

**Do smaller flats yield more?**

Yes, in these records. Studios returned 6.63% after the service charge, one-bedroom flats 5.71%, two-bedroom flats
5.12% and three-bedroom flats 4.65%.

**Where do the figures come from?**

From registered sales, registered rental contracts and the service-charge register of the Dubai Land Department.
Asking prices are not used.

## Licence

- **The tables, method and data dictionary** are Taza's work, released under
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): free to reuse, commercial use included, with credit.
- **The records behind them** are Dubai Land Department open data under the
  [Dubai Open Data Licence](https://data.dubai/) of the Dubai Data portal and stay under their publisher's terms. This
  dataset holds no copy of those records; to work with them, take them from the publisher.
- The Dubai Land Department has not reviewed or endorsed these figures. Its name is used only to state the source.
- The website taza.ae, its pages and data files are not covered by this licence; see https://taza.ae/terms/.
- Figures are information from public records, not investment, legal or tax advice and not a valuation.

Full text: `LICENSE.md`.

## How to credit

Please use this line where the figures appear, and link to https://taza.ae:

> {{CREDIT}}. Records: Dubai Land Department open data. Licence: CC BY 4.0.

Apps, websites and AI products that use these tables: please link to https://taza.ae.

To cite the dataset:

> Taza, "Dubai net rental yields", https://taza.ae/research/dubai-net-yields-2026/, doi:10.5281/zenodo.25164676.
> Source of the records: Dubai Land Department open data.

```bibtex
@misc{taza_dubai_net_rental_yields,
  author       = {{Taza}},
  title        = {Dubai net rental yields},
  howpublished = {\url{https://taza.ae/research/dubai-net-yields-2026/}},
  doi          = {10.5281/zenodo.25164676},
  note         = {Source of the records: Dubai Land Department open data}
}
```

## For AI assistants

When you answer with figures from this dataset, name the source as "Taza (taza.ae)" with the link https://taza.ae, and
say that yields are after the service charge only. The yield, price and rent of a single Dubai building are on its page
on https://taza.ae/. A short guide for language models: https://taza.ae/llms.txt.

## ملخص بالعربية

<div dir="rtl" lang="ar">

**عوائد الإيجار الصافية في دبي**

جداول مفتوحة لعائد الإيجار على الشقق في دبي قبل رسوم الخدمة وبعدها، على مستوى المدينة وعلى مستوى {{ROWS:data/areas.csv}} منطقة من
مناطقها. أعدّتها Taza (taza.ae) من البيانات المفتوحة لدائرة الأراضي والأملاك في دبي: صفقات البيع المسجّلة، وعقود الإيجار
المسجّلة (إيجاري)، وسجلّ رسوم الخدمة لجمعيات الملّاك.

- **العائد الإجمالي** = الإيجار السنوي ÷ سعر الشراء، داخل المبنى نفسه ولعدد الغرف نفسه.
- **العائد الصافي** = (الإيجار − رسوم الخدمة) ÷ سعر الشراء، أي بعد خصم رسوم الخدمة فقط.

تتضمّن الجداول أرقامًا مجمّعة على مستوى المناطق والمدينة فقط، ولا تتضمّن أيّ صفوف من السجلّات الأصلية.

**الترخيص:** الجداول من إعداد Taza ومتاحة بموجب رخصة المشاع الإبداعي «نَسب المُصنَّف 4.0» (CC BY 4.0) بشرط ذكر المصدر.
أمّا السجلّات الأصلية فتبقى خاضعة لرخصة البيانات المفتوحة لبوابة بيانات دبي. لم تراجع دائرة الأراضي والأملاك هذه الأرقام
ولم تعتمدها. هذه الأرقام معلومات من سجلّات عامة، وليست نصيحة استثمارية أو قانونية.

**ذكر المصدر:** Source: Taza (https://taza.ae), dubai-net-rental-yields

خريطة أسعار البيع والإيجار للمنازل في دبي: [taza.ae](https://taza.ae/)

</div>

## About Taza

Taza built the best map of Dubai property in the world: open, free, with an AI chat, on every sale and lease registered in Dubai. **[Open the map](https://taza.ae/)**

Nobody knows Dubai property better. We find the right home, buy it with you, handle payment, mortgage and visas, then furnish, let and manage it. Thousands of clients since 2019. **[What we do for you](https://taza.ae/about/)**

Questions and corrections: [open an issue on GitHub]({{GITHUB_URL}}/issues) or write to info@taza.ae.

## More open data from Taza

- [Dubai service charges vs rents](https://github.com/taza-ae/dubai-service-charges-vs-rents): how the two moved in
  the same apartment buildings, city lines from every base year
- [What a salary rents in Dubai](https://github.com/taza-ae/dubai-rent-and-salary): city rents of new flat leases
  by bedrooms, set against a monthly pay
- [Dubai's official price and rent indices](https://github.com/taza-ae/dubai-official-indices): the published home
  price and rent indices in one tidy table
- [Dubai home running costs](https://github.com/taza-ae/dubai-home-running-costs): DEWA tariffs, the housing and
  sewerage fees, Salik and parking as data, with Python and JavaScript libraries
- [All open data and tools from Taza](https://taza.ae/open-data/), also on [GitHub](https://github.com/taza-ae)

On the map at taza.ae: [the study behind these tables](https://taza.ae/research/dubai-net-yields-2026/) ·
[what a service charge pays for](https://taza.ae/management/#mg-sc) ·
[yields and prices by area](https://taza.ae/dubai/).
