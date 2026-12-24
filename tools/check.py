#!/usr/bin/env python3
"""Checks on the published tables. Standard library only, no network: python3 tools/check.py

- the tables agree with themselves: net yield is gross yield minus the service charge drag, ranks follow the
  yields, the service charge quarters and median are in order, months run without a gap;
- the tables agree with each other: the city figures and the area figures are the same in the "levels" files;
- the README states the city gross and net yield that data/city.csv holds;
- no table has a column that names a building, a project or a person, or gives the lowest or highest building.
"""
import csv
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORBIDDEN = re.compile(r"building_net_(min|max)|service_charge_(min|max)|(building|project|developer|owner|tenant|landlord|person)_?(name|id|number|no)\b", re.I)
errors = []


def table(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for column in rows[0]:
        if FORBIDDEN.search(column):
            errors.append("%s: column %s should not be published" % (name, column))
    return rows


def close(a, b, by=0.021):
    return abs(float(a) - float(b)) <= by


city = table("city.csv")
areas = table("areas.csv")
city_levels = {r["scope"]: r for r in table("city-levels.csv")}
area_levels = {r["area"]: r for r in table("areas-levels.csv")}
months = [r["month"] for r in table("index-monthly.csv")]

for r in city + areas:
    name = r.get("scope") or r["area"]
    if not close(float(r["gross_yield_pct"]) - float(r["service_charge_drag_points"]), r["net_yield_pct"]):
        errors.append("%s: gross minus drag is not the net yield" % name)
    if not 0 < float(r["net_yield_pct"]) < float(r["gross_yield_pct"]) < 20:
        errors.append("%s: yields out of range" % name)

for rank, key in (("rank_net", "net_yield_pct"), ("rank_gross", "gross_yield_pct")):
    order = sorted(areas, key=lambda r: int(r[rank]))
    if [int(r[rank]) for r in order] != list(range(1, len(areas) + 1)):
        errors.append("areas.csv: %s is not 1 to %d" % (rank, len(areas)))
    if any(float(a[key]) < float(b[key]) for a, b in zip(order, order[1:])):
        errors.append("areas.csv: %s does not follow %s" % (rank, key))
for r in areas:
    low, mid, high = (float(r["service_charge_%s_aed_sqft" % k]) for k in ("p25", "median", "p75"))
    if not low <= mid <= high:
        errors.append("areas.csv: %s: service charge quarter, median and three quarters are out of order" % r["area"])
    other = area_levels.get(r["area"])
    if other is None:
        errors.append("areas-levels.csv has no row for %s" % r["area"])
    elif not (close(other["net_12m"], r["net_yield_pct"]) and close(other["gross_12m"], r["gross_yield_pct"])):
        errors.append("%s: areas.csv and areas-levels.csv give different yields" % r["area"])
if len(area_levels) != len(areas):
    errors.append("areas.csv and areas-levels.csv list different areas")

for r in city:
    other = city_levels.get(r["scope"])
    if other is None:
        errors.append("city-levels.csv has no row for %s" % r["scope"])
    elif not (close(other["net_12m"], r["net_yield_pct"]) and close(other["gross_12m"], r["gross_yield_pct"])):
        errors.append("%s: city.csv and city-levels.csv give different yields" % r["scope"])

for a, b in zip(months, months[1:]):
    y, m = map(int, a.split("-"))
    if b != "%d-%02d" % ((y, m + 1) if m < 12 else (y + 1, 1)):
        errors.append("index-monthly.csv: %s is followed by %s" % (a, b))

whole = next(r for r in city if r["scope"] == "all sizes")
with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
    readme = f.read()
for label, value in (("gross", whole["gross_yield_pct"]), ("net", whole["net_yield_pct"])):
    if not re.search(r"(?<![\d.])%s\s?%%" % re.escape(value), readme):
        errors.append("README.md does not state the city %s yield of %s%%" % (label, value))

for e in errors:
    print("FAIL  " + e)
print("%d city rows, %d areas, %d months: %s" % (
    len(city), len(areas), len(months), "%d problems" % len(errors) if errors else "all checks passed"))
sys.exit(1 if errors else 0)
