#!/usr/bin/env python3
"""Charts of gross and net rental yield, for Wikimedia Commons and reuse. Plain Python 3, no packages.

  python figures/build_charts.py

Reads data/areas.csv and data/city.csv and writes the two SVGs in figures/.
"""
import csv, os
from xml.sax.saxutils import escape

OUT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(OUT), "data")



# Fonts that Wikimedia's SVG renderer (librsvg) has; Arial for browsers that lack DejaVu.
FONT = "'DejaVu Sans', 'Liberation Sans', Arial, Helvetica, sans-serif"

SEA = "#c6ecff"
LAND = "#f5f3ea"
LAND_EDGE = "#8a8a7a"
ADDED = "#f47230"      # land made from the sea
LOST = "#4a90c8"       # land dug out to water (marinas, canals)
INK = "#202122"
INK2 = "#54595d"
GRID = "#dcdcdc"

SOURCE = "Data: Taza (taza.ae), 2026"


def t(s):
    return escape(str(s))


def write_if_changed(path, text):
    """iCloud Desktop makes conflict copies on needless rewrites: only write when the bytes differ."""
    data = text.encode("utf-8")
    if os.path.exists(path):
        with open(path, "rb") as f:
            if f.read() == data:
                print("same   ", os.path.basename(path))
                return
    with open(path, "wb") as f:
        f.write(data)
    print("written", os.path.basename(path), f"{len(data)/1024:.0f} KB")


GROSS = "#84b9f3"   # light step of one blue ramp
NET = "#1757ac"     # dark step of the same ramp
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"]   # fixed categorical order, validated


def rows(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def head(W, H, title, desc):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'font-family="{FONT}" fill="{INK}">',
            f'<title>{t(title)}</title>', f'<desc>{t(desc)}</desc>',
            f'<rect width="{W}" height="{H}" fill="#ffffff"/>']


def spread(items, gap):
    """Push end labels apart vertically: items are [y, ...], sorted by y; returns new ys."""
    ys = [i[0] for i in items]
    for _ in range(50):
        moved = False
        for k in range(1, len(ys)):
            if ys[k] - ys[k - 1] < gap:
                d = (gap - (ys[k] - ys[k - 1])) / 2
                ys[k - 1] -= d; ys[k] += d; moved = True
        if not moved:
            break
    return ys



# ---------------------------------------------------------------- gross and net yield by area

def by_area():
    data = sorted(rows("areas.csv"), key=lambda r: -float(r["net_yield_pct"]))
    city = {r["scope"]: r for r in rows("city.csv")}["all sizes"]
    rh = 25
    W = 1000
    L, R, T = 260, 80, 130
    H = T + rh * len(data) + 90
    lo, hi = 3, 9
    X = lambda v: L + (v - lo) / (hi - lo) * (W - L - R)
    title = "Gross and net rental yield of apartments by area, Dubai"
    out = head(W, H, title, "Gross and net rental yield of apartments in 26 areas of Dubai, 12 months to 30 November "
               "2026. Net yield is rent less the building's service charge, over price. From Dubai Land Department "
               "open data. Data: Taza (taza.ae), dubai-net-rental-yields, CC BY 4.0.")
    out.append(f'<text x="24" y="34" font-size="22" font-weight="bold">{t(title)}</text>')
    out.append(f'<text x="24" y="60" font-size="14" fill="{INK2}">12 months to 30 November 2026 · net = rent less '
               f'service charge, as a share of price</text>')
    # legend
    out.append(f'<circle cx="30" cy="90" r="6" fill="{GROSS}"/><text x="42" y="95" font-size="13">Gross yield</text>'
               f'<circle cx="150" cy="90" r="6" fill="{NET}"/><text x="162" y="95" font-size="13">Net yield</text>'
               f'<line x1="270" x2="270" y1="82" y2="98" stroke="{INK2}" stroke-dasharray="4 3"/>'
               f'<text x="280" y="95" font-size="13">Dubai, all areas: gross {float(city["gross_yield_pct"]):.2f}%, '
               f'net {float(city["net_yield_pct"]):.2f}%</text>')
    bot = T + rh * len(data)
    for v in range(lo, hi + 1):
        out.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{T - 8}" y2="{bot}" stroke="{GRID}"/>')
        out.append(f'<text x="{X(v):.1f}" y="{bot + 18}" font-size="12" text-anchor="middle" fill="{INK2}">{v}%</text>')
    for key in ("gross_yield_pct", "net_yield_pct"):
        out.append(f'<line x1="{X(float(city[key])):.1f}" x2="{X(float(city[key])):.1f}" y1="{T - 8}" y2="{bot}" '
                   f'stroke="{INK2}" stroke-dasharray="4 3"/>')
    for i, r in enumerate(data):
        y = T + rh * i + rh / 2
        g, n = float(r["gross_yield_pct"]), float(r["net_yield_pct"])
        out.append(f'<text x="{L - 14}" y="{y + 4.5:.1f}" font-size="13.5" text-anchor="end">{t(r["area"])}</text>')
        out.append(f'<line x1="{X(n):.1f}" x2="{X(g):.1f}" y1="{y:.1f}" y2="{y:.1f}" stroke="#b8c4d4" stroke-width="2"/>')
        out.append(f'<circle cx="{X(g):.1f}" cy="{y:.1f}" r="6" fill="{GROSS}" stroke="#ffffff" stroke-width="2"/>')
        out.append(f'<circle cx="{X(n):.1f}" cy="{y:.1f}" r="6" fill="{NET}" stroke="#ffffff" stroke-width="2"/>')
        out.append(f'<text x="{X(n) - 11:.1f}" y="{y + 4:.1f}" font-size="11.5" text-anchor="end" fill="{INK2}">{n:.2f}</text>')
        out.append(f'<text x="{X(g) + 11:.1f}" y="{y + 4:.1f}" font-size="11.5" fill="{INK2}">{g:.2f}</text>')
    out.append(f'<text x="24" y="{H - 30}" font-size="11.5" fill="{INK2}">Areas with enough matched sales and rents '
               f'in the period. Calculated from Dubai Land Department open data (sales, rent contracts, service charges).</text>')
    out.append(f'<text x="{W - 12}" y="{H - 10}" font-size="10" text-anchor="end" fill="{INK2}">{t(SOURCE)}</text>')
    out.append("</svg>")
    write_if_changed(os.path.join(OUT, "Dubai_rental_yield_by_area_2026.svg"), "\n".join(out) + "\n")


# ---------------------------------------------------------------- yield by number of bedrooms

def by_size():
    city = {r["scope"]: r for r in rows("city.csv")}
    cats = [("studio", "Studio"), ("1br", "1 bedroom"), ("2br", "2 bedrooms"), ("3br", "3 bedrooms"),
            ("all sizes", "All sizes")]
    W, H = 900, 520
    L, R, T, B = 60, 30, 120, 80
    hi = 9
    Y = lambda v: T + (hi - v) / hi * (H - T - B)
    gw = (W - L - R) / len(cats)
    bw = 46
    title = "Rental yield of apartments in Dubai by number of bedrooms"
    out = head(W, H, title, "Gross and net rental yield of apartments in Dubai by number of bedrooms, 12 months to "
               "30 November 2026. Net yield is rent less the building's service charge, over price. From Dubai Land "
               "Department open data. Data: Taza (taza.ae), dubai-net-rental-yields, CC BY 4.0.")
    out.append(f'<text x="24" y="34" font-size="22" font-weight="bold">{t(title)}</text>')
    out.append(f'<text x="24" y="60" font-size="14" fill="{INK2}">12 months to 30 November 2026 · net = rent less '
               f'service charge, as a share of price</text>')
    out.append(f'<rect x="24" y="82" width="14" height="14" rx="2" fill="{GROSS}"/><text x="44" y="94" font-size="13">'
               f'Gross yield</text><rect x="144" y="82" width="14" height="14" rx="2" fill="{NET}"/>'
               f'<text x="164" y="94" font-size="13">Net yield</text>')
    for v in range(0, hi + 1):
        out.append(f'<line x1="{L}" x2="{W - R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{GRID if v else "#a2a9b1"}"/>')
        out.append(f'<text x="{L - 8}" y="{Y(v) + 4:.1f}" font-size="12" text-anchor="end" fill="{INK2}">{v}%</text>')
    for i, (key, name) in enumerate(cats):
        r = city[key]
        cx = L + gw * i + gw / 2
        for j, (col, color) in enumerate((("gross_yield_pct", GROSS), ("net_yield_pct", NET))):
            v = float(r[col])
            x = cx - bw - 1 + j * (bw + 2)
            top, base = Y(v), Y(0)
            # rounded top corners, square at the baseline
            rr = 4
            out.append(f'<path d="M{x:.1f},{base:.1f} V{top + rr:.1f} Q{x:.1f},{top:.1f} {x + rr:.1f},{top:.1f} '
                       f'H{x + bw - rr:.1f} Q{x + bw:.1f},{top:.1f} {x + bw:.1f},{top + rr:.1f} V{base:.1f} Z" fill="{color}"/>')
            out.append(f'<text x="{x + bw / 2:.1f}" y="{top - 6:.1f}" font-size="13" text-anchor="middle" '
                       f'font-weight="bold">{v:.2f}</text>')
        bold = ' font-weight="bold"' if key == "all sizes" else ""
        out.append(f'<text x="{cx:.1f}" y="{Y(0) + 20:.1f}" font-size="13.5" text-anchor="middle"{bold}>{t(name)}</text>')
        out.append(f'<text x="{cx:.1f}" y="{Y(0) + 37:.1f}" font-size="11" text-anchor="middle" fill="{INK2}">'
                   f'{int(r["buildings"])} buildings</text>')
    out.append(f'<text x="24" y="{H - 12}" font-size="11.5" fill="{INK2}">Calculated from Dubai Land Department open '
               f'data (sales, rent contracts, service charges).</text>')
    out.append(f'<text x="{W - 12}" y="{H - 12}" font-size="10" text-anchor="end" fill="{INK2}">{t(SOURCE)}</text>')
    out.append("</svg>")
    write_if_changed(os.path.join(OUT, "Dubai_rental_yield_by_bedrooms_2026.svg"), "\n".join(out) + "\n")


if __name__ == "__main__":
    by_area()
    by_size()
