# Dubai net rental yields, 12 months to 30 November 2026: method

Taza research, 12 December 2026. This file says how the figures of the study are made: the sources, the rules, the thresholds and the
known limits. Section 6 says how close a recount from the open files comes. The definitions are the ones the live pages of taza.ae use for "gross yield" and "yield after the charge";
the study adds only the aggregation to areas and to the city (section 5) and three exclusions (section 4).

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

The unit of the study is a **pair: one finished apartment building and one bedroom size** (studio, 1, 2, 3 bedrooms; 4 and 5+ exist but
almost never pass the thresholds). Rent and price are never taken from different buildings.

**Which rows belong to a building.** A sale or a contract belongs to a building by the register's own project number
(`project_number`), or, for the towers the register files without a number, by the building name inside its area. Rental contracts
carry no building name, so contracts without a project number are used only where their exact registered area ties them to one
building (the main rules are on https://taza.ae/research/).

**Sales counted.**
- `trans_group_en` = Sales, property type Unit, a home (not an office, shop, hotel room or whole building), usage Residential or Hospitality.
- Price per sq ft between AED 150 and 20,000, area of 18 sq m or more.
- Left out: a sale under half or over three times the building's own median price per sq ft of the last 36 months (part shares, register slips).
- Left out of every median: block deals, meaning three or more resales in one building on one day at one price per sq ft (within 1.5%)
  or at one price for one size, and resales at that same block price within 90 days.
- Bedrooms from `rooms_en`.
- Sales that the register flags as off-plan are kept when the building is finished (they are the developer's last sales after handover).
  Among the 1,131 pairs of the study, 16 stand on a sample where half or more of the sales carry that flag.

**Contracts counted.**
- Usage Residential, a flat, one unit per contract (`no_of_prop` 1 or empty), rent AED 8,000 to 3,000,000 a year and AED 15 to 700 per sq ft, area of 18 sq m or more.
- Three or more contracts of one size in one building that start on one day at one rent count as one contract.
- Bedrooms from `ejari_property_sub_type_en`.

**Price of the pair** = median price of its sales in the 12 months. Needs **5 or more sales**.
A larger size priced below a smaller size of the same building on fewer than 10 sales is treated as a sample of odd flats and gets no price.

**Rent of the pair** = median yearly rent of its **new** contracts (`contract_reg_type_en` = New) in the 12 months, when there are
**5 or more**; otherwise the median of all contracts, renewals included, when there are 5 or more. If the new contracts stand more than
20% above all contracts of the size, all contracts are used. The rent is rounded to AED 500. The building tables record which basis each pair uses.

**Gross yield of the pair** = rent ÷ price. A result outside 1.5% to 15% is a mismatch of the two samples and is dropped.
Buildings not finished have no yield.

**Size of the flat** = median registered area of the size's sales in the building over the last 36 months, in sq ft.

**Service charge.** For each building, the latest budget year in the DLD register: the sum of all Residential budget lines per sq ft a
year, minus the line "Income". Lines for unit air conditioning are kept apart (they are billed by use, and the building tables keep them in their
own column); parking, meter installation and storage units are lump sums and are left out. This rule gives the same figure as the DLD
Service Charge Index for 11 of 11 buildings read by hand. The register has no project number of its own. Part of its entries carry a
project id that leads to one through the DLD `projects` file; this study ties every entry to a building by its name and community; where the towers of one project have different charges, the middle one is used and the
lowest and highest are given beside it. The charge used for a building is shown on that building's page on
taza.ae, where it can be checked against the index.

**Net yield of the pair** = (rent − service charge per sq ft × size in sq ft) ÷ price.
"Net" here means **after the service charge only**. See section 7.

## 4. What the study leaves out, and why

Counts are pairs. Start: 1,719 pairs with a gross yield in 965 finished buildings (of 1,973 finished apartment buildings on the map;
the other 1,008 have fewer than 5 sales or 5 contracts for every size).

| Left out | Pairs | Why |
|---|---|---|
| Hotel and serviced apartments | 112 | Flagged by the service-charge register, by name, or by a fifth or more of the sales registered as Hospitality. Their rent contracts and running costs are a different product. |
| A building hardly let | 1 | 80+ homes and contracts for under 3% of them in 12 months. |
| No service charge in the DLD register | 470 | No net yield can be stated. They keep a gross yield on the site and are in no net or "matched gross" figure. |
| Service charge budget older than 2025 | 5 | Too old to set against 2026 rents. |

Left: **1,131 pairs in 659 buildings**, standing on 15,327 sales and 59,819 rental contracts. Budget years: 2026 for 1,102 pairs, 2025 for 29. Rent stands on new contracts for 1,111 pairs and on all contracts for 20.

Villas and townhouses are not in the study: the register lists no service charge for them.

## 5. Buildings, areas, the city

- **Building** = average of its pairs, weighted by the number of contracts behind each pair's rent. Gross and net use the same pairs and the same weights.
- **Area** = the same weighted average over all pairs of the area. Areas are market areas as on taza.ae (Jumeirah Village Circle, Business Bay and so on),
  not the administrative areas of the register. **An area is shown with 5 or more buildings and 100 or more contracts**; 26 areas pass. Buildings of
  smaller areas stay in the building files and in the city figure.
- **City** = the same weighted average over all 1,131 pairs. **By size** = over the pairs of that size.
- **Service charge drag** = gross minus net, in percentage points. **Share of rent** = service charge in AED a year ÷ rent, weighted the same way.
- **Spread inside an area** = lowest, 25th percentile, median, 75th percentile and highest net yield among the area's buildings.
- Ranks, counts of buildings above or below a line, and spreads are taken from the building figures rounded to two decimals.

Weighting by contracts means the figure describes the flats that are actually let: studios and one-bedrooms weigh more than large flats.
The gross yield of the study (7.05%) is for the 1,131 pairs with a service charge on record. Over all 1,606 pairs with a gross yield
(hotel apartments left out) it is 6.94%.

## 6. Reproducing it

This repository holds the city and area tables. Figures of single buildings are on their pages on https://taza.ae/.

Take the three DLD tables of section 1, apply section 3 per project number and bedroom size, then section 4 and section 5.
A plain recount of that kind, joining the service charge by the register's project number (which exists for about a quarter of
the buildings) and skipping the block-deal and outlier rules, lands near the study's figures and not exactly on them: on the same
building and size the gross yields differ by a median of 0.00 points and the net yields by 0.02 points. The join of the service
charge to a building is by name and community, and that list is not part of this repository; the charge used for a building is shown
on its page on taza.ae.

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
6. **Small samples.** A pair can stand on 5 sales and 5 contracts. Area and city figures stand on hundreds or thousands of records; a single
   building's figure should be read with its counts, which the building's page gives.
7. **The flat itself.** Floor, view and condition are not in the register.
8. **Service charge join.** Tied by name and community (section 3). The charge used for each building is shown on its page so it can be checked.

Figures are information from public records, not investment, legal or tax advice and not a valuation.
