#!/usr/bin/env python3
"""GDP of European countries by quarter, adjusted for inflation, season and working days, from Eurostat (table namq_10_gdp).

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
Python standard library only.
"""
import csv, datetime, gzip, io, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
API = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/"
NOTE = {"b": "break", "d": "definition differs", "e": "estimate", "p": "provisional"}
URL = API + "namq_10_gdp/Q.CLV20_MEUR.SCA.B1GQ.?format=TSV"   # GDP in chain-linked volumes, millions of euros at 2020 prices
RAW, HEAD, LIMIT = "namq_10_gdp.tsv.gz", "freq,unit,s_adj,na_item,geo", 270
KEYS = {"Q,CLV20_MEUR,SCA,B1GQ"}; K, = KEYS
# Eurostat code: (our code, name)
GEO = {"EU27_2020": ("EU27", "European Union"), "EA21": ("EA21", "Euro area"), "AL": ("AL", "Albania"), "AT": ("AT", "Austria"), "BA": ("BA", "Bosnia and Herzegovina"), "BE": ("BE", "Belgium"), "BG": ("BG", "Bulgaria"), "CH": ("CH", "Switzerland"), "CY": ("CY", "Cyprus"), "CZ": ("CZ", "Czechia"), "DE": ("DE", "Germany"), "DK": ("DK", "Denmark"), "EE": ("EE", "Estonia"), "EL": ("GR", "Greece"),
       "ES": ("ES", "Spain"), "FI": ("FI", "Finland"), "FR": ("FR", "France"), "HR": ("HR", "Croatia"), "HU": ("HU", "Hungary"), "IE": ("IE", "Ireland"), "IS": ("IS", "Iceland"), "IT": ("IT", "Italy"), "LT": ("LT", "Lithuania"), "LU": ("LU", "Luxembourg"), "LV": ("LV", "Latvia"), "ME": ("ME", "Montenegro"), "MK": ("MK", "North Macedonia"), "MT": ("MT", "Malta"), "NL": ("NL", "Netherlands"), "NO": ("NO", "Norway"), "PL": ("PL", "Poland"),
       "PT": ("PT", "Portugal"), "RO": ("RO", "Romania"), "RS": ("RS", "Serbia"), "SE": ("SE", "Sweden"), "SI": ("SI", "Slovenia"), "SK": ("SK", "Slovakia"), "TR": ("TR", "Turkey"), }
LEFT_OUT = {"EA", "EA12", "EA19", "EA20"}   # older make-ups of the euro area
live = "--offline" not in sys.argv; f = ROOT / "archive" / RAW
if live:
    for i in range(5):
        try: b = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "DataHub (+https://datahub.io)"}), timeout=180).read(); break
        except OSError:
            if i == 4: raise
            time.sleep(15 * (i + 1))
    b = gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b; assert b.startswith(HEAD.encode()) and b.count(b"\n") > 25, ("not the table", b[:200]); f.write_bytes(gzip.compress(b, 9, mtime=0))
r = csv.reader(io.TextIOWrapper(gzip.open(f), "utf-8"), delimiter="\t"); h = next(r); assert h[0] == HEAD + "\\TIME_PERIOD", h[0]
V = {}; flags = {}
for line in r:
    key, geo = line[0].rsplit(",", 1); assert key in KEYS and (key, geo) not in V, line[0]; V[key, geo] = {}
    for p, v in zip(h[1:], line[1:]):
        v = v.split()
        if v and v[0] != ":":
            V[key, geo][p.strip()] = float(v[0]); assert set("".join(v[1:])) <= set(NOTE), ("new flag", v)
            if v[1:]: flags[geo, p.strip()] = "; ".join(NOTE[x] for x in sorted("".join(v[1:])))
got = {g for k, g in V}; assert got == set(GEO) | LEFT_OUT, ("countries changed", got ^ (set(GEO) | LEFT_OUT))
num = lambda q: int(q[:4]) * 4 + int(q[-1]); BIG = ("EU27", "EA21", "DE", "FR", "IT", "ES", "PL")
def check(g, code, s):
    k = sorted(s); assert k and all(num(b) - num(a) == 1 for a, b in zip(k, k[1:])), ("quarter missing", g)
    if live and code in BIG: assert (datetime.date.today() - datetime.date(int(k[-1][:4]), int(k[-1][-1]) * 3 - 2, 1)).days <= LIMIT, ("source has stopped", g, k[-1])
    return k
order = sorted(GEO.items(), key=lambda t: (t[1][0] not in ("EU27", "EA21"), t[1][1])); rows = []
pct = lambda s, a, b: f"{100 * s[b] / s[a] - 100:.2f}" if a in s else ""
for g, (code, name) in order:
    s = V[K, g]
    if not s: print("no figures:", g); continue
    k = check(g, code, s); assert all(100 < v < 2e7 for v in s.values())
    for q in k:
        y, n = int(q[:4]), int(q[-1]); prev = f"{y}-Q{n - 1}" if n > 1 else f"{y - 1}-Q4"
        rows.append({"quarter": f"{y}-{n * 3 - 2:02d}-01", "country_code": code, "country": name, "gdp_million_euros_2020_prices": f"{s[q]:.1f}", "growth_on_quarter_percent": pct(s, prev, q), "growth_on_year_percent": pct(s, f"{y - 1}-Q{n}", q), "note": flags.get((g, q), "")})
with open(ROOT / "data" / "quarterly.csv", "w", newline="") as h: w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(len(rows), "rows,", len(GEO), "areas, to", max(x["quarter"] for x in rows))
