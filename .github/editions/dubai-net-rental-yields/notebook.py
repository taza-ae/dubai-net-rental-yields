# %% [markdown]
# # Dubai rental yields: starter notebook
#
# Rental yield of Dubai apartments **before and after the building service charge**, by area and for the city.
# The tables are made by [Taza](https://taza.ae/) from Dubai Land Department open records: registered sales,
# rental contracts (Ejari) and the service-charge register.
#
# - **Gross yield** = a year's rent ÷ price, inside one building and one bedroom size.
# - **Net yield** = (rent − service charge) ÷ price. After the service charge only; vacancy, fees and repairs are not deducted.
#
# [Taza](https://taza.ae/): the best map of Dubai property, open and free, with AI chat. Open data and tools from the people who know Dubai homes best.
#
# Study: [taza.ae/research/dubai-net-yields-2026](https://taza.ae/research/dubai-net-yields-2026/) ·
# GitHub: [taza-ae/dubai-net-rental-yields](https://github.com/taza-ae/dubai-net-rental-yields) ·
# Yields of single buildings: [taza.ae](https://taza.ae/)

# %%
import glob
import os

import matplotlib.pyplot as plt
import pandas as pd

pd.set_option("display.width", 160)

RELEASE = "v1.0.5"  # the GitHub release this edition was built from


def table(name):
    """Find a CSV of the dataset on Kaggle; elsewhere read it from GitHub."""
    hits = glob.glob(f"/kaggle/input/**/{name}", recursive=True)
    if hits:
        return pd.read_csv(hits[0])
    return pd.read_csv(f"https://raw.githubusercontent.com/taza-ae/dubai-net-rental-yields/{RELEASE}/data/{name}")


city = table("city.csv")
areas = table("areas.csv")
levels = table("areas-levels.csv")
index = table("index-monthly.csv")
print("Period of the records:", city["period"].iloc[0])
city[["scope", "gross_yield_pct", "net_yield_pct", "service_charge_share_of_rent_pct", "buildings", "rental_contracts"]]

# %% [markdown]
# ## Areas from highest to lowest yield after the service charge

# %%
cols = ["area", "gross_yield_pct", "net_yield_pct", "service_charge_median_aed_sqft", "price_aed_sqft", "buildings", "rental_contracts"]
areas.sort_values("net_yield_pct", ascending=False)[cols].reset_index(drop=True)

# %% [markdown]
# ## What the service charge takes, area by area
#
# The full bar is the gross yield; the dark part is what is left after the service charge.

# %%
a = areas.sort_values("net_yield_pct")
fig, ax = plt.subplots(figsize=(9, 9))
ax.barh(a["area"], a["gross_yield_pct"], color="#9fd8cf", label="Before the service charge (gross)")
ax.barh(a["area"], a["net_yield_pct"], color="#0f3b5f", label="After the service charge (net)")
ax.set_xlabel("Yield, % a year")
ax.set_title("Dubai apartments: rental yield by area", pad=28)
ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=2, frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.01, 0.005, "Source: Taza (https://taza.ae), dubai-net-rental-yields. Records: Dubai Land Department open data.", fontsize=8, color="#555")
plt.tight_layout()
plt.show()

# %% [markdown]
# ## Price against yield
#
# Cheaper areas per square foot tend to yield more. Bubble size = rental contracts behind the figure.

# %%
fig, ax = plt.subplots(figsize=(9, 6))
ax.scatter(areas["price_aed_sqft"], areas["net_yield_pct"], s=areas["rental_contracts"] / 15, color="#1f7a8c", alpha=0.6)
for _, r in areas.iterrows():
    ax.annotate(r["area"], (r["price_aed_sqft"], r["net_yield_pct"]), fontsize=7, xytext=(4, 2), textcoords="offset points")
ax.set_xlabel("Price, AED per sq ft")
ax.set_ylabel("Net yield, % a year")
ax.set_title("Net yield and price per sq ft in the areas of Dubai", loc="left")
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.01, 0.005, "Source: Taza (https://taza.ae), dubai-net-rental-yields. Records: Dubai Land Department open data.", fontsize=8, color="#555")
plt.tight_layout(rect=(0, 0.03, 1, 1))
plt.show()

# %% [markdown]
# ## Last winter and now
#
# The same buildings at two levels of price and rent (`areas-levels.csv`). A negative change means the yield after
# the service charge fell.

# %%
levels[["area", "net_before", "net_now", "net_change_points", "rent_new_chg", "price_chg"]].sort_values("net_change_points")

# %%
fig, ax = plt.subplots(figsize=(9, 4))
for col, label, color in [
    ("resale_price_index", "Resale price", "#0f3b5f"),
    ("new_contract_rent_index", "Rent, new contracts", "#1f7a8c"),
    ("renewal_rent_index", "Rent, renewals", "#9fd8cf"),
]:
    ax.plot(index["month"], index[col], label=label, color=color, linewidth=2)
ax.axhline(100, color="#999", linewidth=0.8)
ax.set_ylabel("Index, last winter = 100")
ax.set_title("Dubai apartments: index by month", loc="left")
ax.set_xticks(index["month"][::3])
ax.legend(frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.text(0.01, 0.005, "Source: Taza (https://taza.ae), dubai-net-rental-yields. Records: Dubai Land Department open data.", fontsize=8, color="#555")
plt.tight_layout(rect=(0, 0.03, 1, 1))
plt.show()

# %% [markdown]
# ## Ideas to try
#
# - Join these areas to other Dubai data by name with [dubai-area-names](https://github.com/taza-ae/dubai-area-names).
# - Compare the spread inside an area (`building_net_p25_pct` to `building_net_p75_pct`): the building matters more than the area.
# - Look up any single building's yield, price and rent on [taza.ae](https://taza.ae/).
#
# **Credit:** Source: Taza (https://taza.ae), dubai-net-rental-yields. Records: Dubai Land Department open data. Licence: CC BY 4.0.
