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
| `service_charge_min_aed_sqft`, `service_charge_max_aed_sqft` | Lowest and highest building charge in the area |
| `price_aed_sqft`, `rent_aed_sqft` | Weighted price and yearly rent per sq ft |
| `buildings`, `building_size_pairs`, `sales`, `rental_contracts` | Sample behind the row |
| `building_net_min_pct`, `building_net_p25_pct`, `building_net_median_pct`, `building_net_p75_pct`, `building_net_max_pct` | Spread of net yield among the area's buildings |
| `period` | Period of the records |
| `taza_url` | The area's page on taza.ae |
