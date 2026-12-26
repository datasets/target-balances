"""Build TARGET balances of the euro area national central banks and the ECB, end of each month since May 2008,
from the ECB Data Portal, dataset TGB (series TGB.M.<area>.E.A094T.U2.EUR.E):
https://data-api.ecb.europa.eu/service/data/TGB/M...A094T.U2.EUR.E?format=csvdata

Millions of euros; positive is a claim on the Eurosystem, negative a liability. Writes data/target-balances.csv.
Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = "https://data-api.ecb.europa.eu/service/data/TGB/M...A094T.U2.EUR.E?format=csvdata"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
NAMES = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "DE": "Germany", "EE": "Estonia", "ES": "Spain",
         "FI": "Finland", "FR": "France", "GR": "Greece", "HR": "Croatia", "IE": "Ireland", "IT": "Italy", "LT": "Lithuania",
         "LU": "Luxembourg", "LV": "Latvia", "MT": "Malta", "NL": "Netherlands", "PT": "Portugal", "SI": "Slovenia", "SK": "Slovakia",
         "4F": "European Central Bank", "U4": "Central banks outside the euro area"}


def fetch(req, tries=5):
    """The ECB's service sometimes stalls for GitHub's runners, so try again before giving up."""
    for n in range(tries):
        try:
            return urllib.request.urlopen(req, timeout=60).read().decode("utf-8-sig")
        except OSError as e:
            if n == tries - 1:
                raise
            print(f"try {n + 1} failed: {e}; waiting")
            time.sleep(20 * (n + 1))


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    rows = list(csv.DictReader(io.StringIO(fetch(req))))
    out = []
    for r in rows:
        assert (r["UNIT"], r["UNIT_MULT"], r["BS_ITEM"]) == ("EUR", "6", "A094T"), r["KEY"]
        area = r["REF_AREA"]
        assert area in NAMES, f"unknown area {area}"
        if r["OBS_VALUE"] == "":
            continue
        out.append([r["TIME_PERIOD"], NAMES[area], area, r["OBS_VALUE"]])
    out.sort(key=lambda x: (x[0], x[1]))
    assert len(out) > 4000 and len({(x[0], x[2]) for x in out}) == len(out)
    with open(ROOT / "data" / "target-balances.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", "central_bank", "code", "balance_eur_m"])
        w.writerows(out)
    print(f"{len(out)} rows, {out[0][0]} to {out[-1][0]}, {len({x[2] for x in out})} central banks")


if __name__ == "__main__":
    main()
