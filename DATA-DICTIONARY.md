# Data dictionary

All files are UTF-8 CSV with a header row, comma separated, text fields quoted where they contain a comma. Empty cell = no
value. Money is in UAE dirhams (AED), areas in square feet, yields in percent a year. `period` is the same in every row:
`2025-12-01/2026-11-30`. Terms are defined in `METHOD.md`.

Words used below:

- **pair**: one finished building and one bedroom size, with 5 or more sales and 5 or more rental contracts in the period.
- **gross yield**: median yearly rent ÷ median price of the pair.
- **net yield**: (rent − service charge per sq ft × size of the flat) ÷ price. After the service charge only.
- **weighted**: averaged over pairs, each pair weighted by the number of rental contracts behind its rent.

## `data/city.csv`

| Column | Meaning |
|---|---|
| `scope` | `all sizes`, `studio`, `1br`, `2br` or `3br` |
| `gross_yield_pct` | Weighted gross yield of the pairs that have a service charge on record |
| `net_yield_pct` | Weighted net yield of the same pairs |
| `service_charge_drag_points` | Gross minus net, percentage points |
| `service_charge_share_of_rent_pct` | Service charge in AED a year ÷ rent, weighted |
| `price_aed_sqft` | Weighted price per sq ft of the pairs |
| `rent_aed_sqft` | Weighted yearly rent per sq ft |
| `service_charge_aed_sqft` | Weighted service charge per sq ft a year |
| `buildings` | Buildings behind the row |
| `building_size_pairs` | Pairs behind the row |
| `sales` | Registered sales behind the prices |
| `rental_contracts` | Rental contracts behind the rents |
| `period` | Period of the records |

## `data/areas.csv`

One row per market area with 5 or more buildings and 100 or more rental contracts. Areas are market areas as named on
taza.ae, not the administrative areas of the register.

| Column | Meaning |
|---|---|
| `area` | Name of the area |
| `rank_net` | Place among the 26 areas by net yield, 1 = highest |
| `rank_gross` | Place by gross yield |
| `gross_yield_pct`, `net_yield_pct` | Weighted over the area's pairs |
| `service_charge_drag_points` | Gross minus net, percentage points |
| `service_charge_share_of_rent_pct` | Service charge ÷ rent, weighted |
| `service_charge_median_aed_sqft` | Median service charge among the area's buildings, AED per sq ft a year |
| `service_charge_p25_aed_sqft`, `service_charge_p75_aed_sqft` | The middle half of the area's buildings: a quarter pay less than the first figure, a quarter more than the second |
| `price_aed_sqft`, `rent_aed_sqft` | Weighted price and yearly rent per sq ft |
| `buildings`, `building_size_pairs`, `sales`, `rental_contracts` | Sample behind the row |
| `building_net_p25_pct`, `building_net_median_pct`, `building_net_p75_pct` | Spread of net yield among the area's buildings |
| `period` | Period of the records |
| `taza_url` | The area's page on taza.ae |

# Last winter and now: `areas-levels.csv`, `city-levels.csv`, `index-monthly.csv`

UTF-8 CSV, comma separated, header row. Empty cell = too few records for a figure. Yields in percent a year, changes in percent.
**Last winter** = 1 December 2025 to 28 February 2026. **Now** = 1 September to 30 November 2026. **12 months** = 1 December 2025 to
30 November 2026. All comparisons are on the same buildings and bedroom sizes. Source of the records: Dubai Land Department open data
(files of 1 December 2026; service-charge register of 22 September 2026). Calculation: Taza.
In the study's working folder the three files are named `areas.csv`, `city.csv` and `index_monthly.csv`; on taza.ae and on GitHub they are published
as `areas-levels.csv`, `city-levels.csv` and `index-monthly.csv`, beside the 12-month tables `areas.csv` and `city.csv`, which are unchanged.

## areas-levels.csv (26 areas with 5+ buildings and 100+ contracts)

| Column | Meaning |
|---|---|
| `area` | Market area as named on taza.ae |
| `dld_area_name` | The name the Dubai Land Department's register uses for the same place (up to two) |
| `rank_net_now`, `rank_net_before` | Place among the 26 by yield after the service charge, now and last winter |
| `net_now`, `net_before` | Yield after the service charge at today's level and at last winter's level. Quote to one decimal |
| `net_change_points` | `net_now` minus `net_before` |
| `gross_now`, `gross_before` | Yield before the service charge, same two levels |
| `net_12m`, `gross_12m` | The 12-month figures published on 12 December 2026 (unchanged) |
| `rent_new_chg`, `rent_new_n_before`, `rent_new_n_now` | Rent on new contracts, now against last winter, same-building index of the area; contracts behind each side |
| `rent_renew_chg`, `rent_renew_n_before`, `rent_renew_n_now` | The same for renewals |
| `price_chg`, `price_n_before`, `price_n_now` | Resale price per sq ft of finished flats, the same; sales behind each side |
| `sc_share_before`, `sc_share_now` | Service charge as a share of the rent |
| `years_before`, `years_now` | Price divided by a year's gross rent |
| `sc_aed_sqft_median`, `sc_aed_sqft_p25`, `sc_aed_sqft_p75` | Registered service charge, AED per sq ft a year: the middle building of the area and the middle half |
| `tenant_pairs` | Building-and-size pairs with 5+ new contracts and 5+ renewals in both periods (shown from 10 pairs) |
| `new_cheaper_share_before`, `new_cheaper_share_now` | Share of those pairs where the median new contract is below the median renewal |
| `new_vs_renewal_gap_pct_before`, `new_vs_renewal_gap_pct_now`, `new_vs_renewal_gap_aed_now` | Median gap, new contract against renewal |
| `buildings`, `pairs` | Buildings and building-and-size pairs behind the yields |
| `net_now_check`, `check_gap_points` | The same yield from the live map's own stored level, and the gap. Above 0.15: treat `net_now` as approximate |
| `taza_url` | The area's page |

## city-levels.csv

`scope` (all sizes, studio, 1br, 2br, 3br); `gross_12m`, `net_12m`; `gross_pre`, `gross_now`, `net_pre`, `net_now` (last winter and now);
`sc_share_pre`, `sc_share_now`; `years_pre`, `years_now`; `rent_chg`, `price_chg` (change of the pairs' rent and price between the two
levels); `buildings`, `pairs`, `sales`, `contracts`.

## index-monthly.csv

`month`; `resale_price_index`, `new_contract_rent_index`, `renewal_rent_index` (average of December 2025 to February 2026 = 100; every
building and bedroom size compared with itself); `resale_sales`, `new_contracts`, `renewals` (records in the month that enter the index).
