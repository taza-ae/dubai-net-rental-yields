# Dubai net rental yields, 12 months to 30 November 2026: method

Taza research, 12 December 2026. This file says in general terms how the figures of the study are made: the sources, what is
counted, what "net" means, what is left out and the known limits. The definitions are the ones the live pages of taza.ae use for
"gross yield" and "yield after the charge".

## 1. Sources

| What | Publisher and file | Where | File date |
|---|---|---|---|
| Sales | Dubai Land Department, `transactions` | Dubai Data portal, https://data.dubai/ (DLD datasets); the same table for the current year: https://dubailand.gov.ae/en/open-data/real-estate-data/ | 1 December 2026 |
| Rental contracts (Ejari) | Dubai Land Department, `rent_contracts` | same | 1 December 2026 |
| Service charges | Dubai Land Department, owners' association service-charge register, `oa_service_charges` | https://data.dubai/en/l/466633 | 22 September 2026 |
| Project status (finished or not), number of homes | Dubai Land Department, `projects`, `buildings`, `units` | Dubai Data portal | 1 December 2026 |

All four are open data under the Dubai Open Data Licence. The study is Taza's own calculation. The Dubai Land Department has not
reviewed or endorsed it.

## 2. Period

Twelve months: **1 December 2025 to 30 November 2026**. A sale is dated by its registration date (`instance_date`), a rental contract by
its start date (`contract_start_date`). The last registered sale in the file is dated 30 November 2026. Deals reach the register with a
delay, so the last weeks of the period are thinner than they will be in a later file.

## 3. One building, one size: how rent and price are matched

The unit of the study is a **pair: one finished apartment building and one bedroom size** (studio, 1, 2 or 3 bedrooms; larger flats
rarely have enough records). Rent and price are never taken from different buildings, so a cheap building's rents are not set
against a dear building's prices.

**Sales.** Registered sales of single homes in finished buildings. Bulk deals, part shares and prices far out of line with the
building's own are left out: they do not show what one flat costs. Prices are registered prices, not asking prices.

**Rental contracts.** Registered yearly contracts (Ejari) for single flats. New contracts are used wherever there are enough of
them; otherwise renewals are counted too. Of the 1,131 pairs, 1,111 stand on new contracts and 20 on all contracts.

**Price and rent of the pair** are medians over the 12 months. A pair with too few sales or too few contracts gets no figure.

**Service charge.** The building's latest yearly budget for homes in the register of the Dubai Land Department, per sq ft.
Charges billed by use, such as the cooling of the flat itself, are not in it. The charge used for a building is shown on that
building's page on taza.ae, where it can be checked against the official Service Charge Index.

**Gross yield of the pair** = median yearly rent ÷ median price.

**Net yield of the pair** = (rent − service charge per sq ft × size in sq ft) ÷ price.
"Net" here means **after the service charge only**. See section 7.

## 4. What the study leaves out, and why

Counts are pairs. Start: 1,719 pairs with a gross yield in 965 finished buildings.

| Left out | Pairs | Why |
|---|---|---|
| Hotel and serviced apartments | 112 | Their rent contracts and running costs are a different product |
| A building hardly let | 1 | Too few of its homes were let in the period for its rent to stand for the building |
| No service charge in the DLD register | 470 | No net yield can be stated. They are in no net or "matched gross" figure |
| Service charge budget older than 2025 | 5 | Too old to set against 2026 rents |

Left: **1,131 pairs in 659 buildings**, standing on 15,327 sales and 59,819 rental contracts. Budget years: 2026 for 1,102 pairs, 2025 for 29.

Villas and townhouses are not in the study: the register lists no service charge for them.

## 5. Buildings, areas, the city

- **Building** = average of its pairs, weighted by the number of contracts behind each pair's rent. Gross and net use the same pairs and the same weights.
- **Area** = the same weighted average over all pairs of the area. Areas are market areas as on taza.ae (Jumeirah Village Circle, Business Bay and so on),
  not the administrative areas of the register. **An area is shown with 5 or more buildings and 100 or more contracts**; 26 areas pass. Buildings of
  smaller areas are in the city figure only.
- **City** = the same weighted average over all 1,131 pairs. **By size** = over the pairs of that size.
- **Service charge drag** = gross minus net, in percentage points. **Share of rent** = service charge in AED a year ÷ rent, weighted the same way.
- **Spread inside an area** = 25th percentile, median and 75th percentile of net yield among the area's buildings.

Weighting by contracts means the figure describes the flats that are actually let: studios and one-bedrooms weigh more than large flats.
The gross yield of the study (7.05%) is for the 1,131 pairs with a service charge on record. Over all 1,606 pairs with a gross yield
(hotel apartments left out) it is 6.94%.

## 6. Checking it

This repository holds the city and area tables. Figures of single buildings are on their pages on https://taza.ae/, each with the
number of sales and contracts behind it.

`python3 tools/check.py` checks that the tables agree with themselves, with each other and with the README.
A second, simpler count from the registers was made for about a quarter of the buildings. On the same building and size its gross
yields differ from the study by a median of 0.00 points and its net yields by 0.02 points.

## 7. Known limits

1. **Net is after the service charge only.** Not deducted: vacancy, letting and management fees, repairs inside the flat, district cooling
   billed by use, insurance, mortgage interest, and the cost of buying (the 4% registration fee and agent's commission). A landlord's
   return on a given flat is lower than the figure here.
2. **Coverage.** The service-charge register has a figure for 659 of the 915 buildings that have a gross yield. Areas made mostly of
   buildings outside the register are missing or thin (the table gives the number of buildings behind each area).
3. **A building needs sales and lettings in the same year.** Buildings that rarely change hands, or that one owner lets whole, are not in the study.
   Newly finished buildings enter with developer prices and first lettings.
4. **Rent is mostly new contracts.** Tenants who renew usually pay less than the new-contract rent, so an owner with a sitting tenant earns
   less than the figure. Prices are registered prices, not asking prices.
5. **2026 was not one market.** Prices and rents moved in March 2026; a 12-month median mixes the months before and after. The study uses the
   plain 12 months because that is the simplest period to check against the registers. The live building pages of taza.ae open on "today's level" instead and can show a
   different figure for the same building; the page's switch "12-month average" gives the figure used here.
6. **Small samples.** Some pairs stand on a handful of sales and contracts. Area and city figures stand on hundreds or thousands of records; a single
   building's figure should be read with its counts, which the building's page gives.
7. **The flat itself.** Floor, view and condition are not in the register.
8. **Service charge.** The register of service charges is separate from the sales and rent registers, and matching them can go wrong for
   a building. The charge used for each building is shown on its page so it can be checked.

Figures are information from public records, not investment, legal or tax advice and not a valuation.
