"""Build data_clean/site_counties.csv, the one file the website reads.

Starts from data_clean/county_table.csv (run build_county_table.py first)
and joins one new source by the county code: NOAA nClimDiv county
temperatures, monthly, 2015 to 2024. Raw files are only read.

Run from the project folder:
    .venv/bin/python scripts/build_site_data.py
"""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data_raw"
CLEAN = ROOT / "data_clean"
OUT = ROOT / "output"
NOAA_FILE = RAW / "climdiv-tmpccy-v1.0.0-20261105"
YEARS = range(2015, 2025)
MISSING_CODE = -99.99

# NOAA numbers the states alphabetically over the 48 contiguous states
# (01 Alabama ... 48 Wyoming), then Hawaii 49 and Alaska 50. The Census Bureau's FIPS
# codes are a different order, so NOAA's number is translated before the join.
NOAA_TO_FIPS = {
    "01": "01", "02": "04", "03": "05", "04": "06", "05": "08", "06": "09",
    "07": "10", "08": "12", "09": "13", "10": "16", "11": "17", "12": "18",
    "13": "19", "14": "20", "15": "21", "16": "22", "17": "23", "18": "24",
    "19": "25", "20": "26", "21": "27", "22": "28", "23": "29", "24": "30",
    "25": "31", "26": "32", "27": "33", "28": "34", "29": "35", "30": "36",
    "31": "37", "32": "38", "33": "39", "34": "40", "35": "41", "36": "42",
    "37": "44", "38": "45", "39": "46", "40": "47", "41": "48", "42": "49",
    "43": "50", "44": "51", "45": "53", "46": "54", "47": "55", "48": "56",
    "49": "15", "50": "02",
}
MONTHS = [f"t{m:02d}" for m in range(1, 13)]

report = []


def say(text=""):
    print(text)
    report.append(text)


# ------------------------------------------------------------- the county table
table = pd.read_csv(CLEAN / "county_table.csv", dtype={"fips": str})
rent_col = next(c for c in table.columns if c.startswith("rent_20"))
say(f"county_table.csv: {len(table):,} rows, {table.shape[1]} columns; rent column {rent_col}")

# --------------------------------------------------------------- read NOAA
widths = [2, 3, 2, 4] + [7] * 12
names = ["noaa_state", "county3", "element", "year"] + MONTHS
noaa = pd.read_fwf(NOAA_FILE, widths=widths, names=names,
                   dtype={"noaa_state": str, "county3": str, "element": str, "year": int})
say(f"NOAA file: {len(noaa):,} rows (one county-year each), years {noaa.year.min()} to {noaa.year.max()}")
noaa = noaa[noaa["year"].isin(YEARS)].copy()
say(f"Filter to 2015-2024: {len(noaa):,} rows kept")

# Cleaning step: -99.99 means "not available", so it becomes missing.
code_cells = int((noaa[MONTHS] == MISSING_CODE).sum().sum())
noaa[MONTHS] = noaa[MONTHS].replace(MISSING_CODE, np.nan)
say(f"Cleaning: monthly temperature, code {MISSING_CODE} (not available) -> missing, {code_cells:,} cells")

unknown = sorted(set(noaa["noaa_state"]) - set(NOAA_TO_FIPS))
assert not unknown, f"NOAA state numbers with no translation: {unknown}"
noaa["fips"] = noaa["noaa_state"].map(NOAA_TO_FIPS) + noaa["county3"]

# Aggregate to one row per county: the mean of each calendar month.
before = len(noaa)
temps = noaa.groupby("fips")[MONTHS].mean().round(1).reset_index()
temps["t_annual"] = temps[MONTHS].mean(axis=1).round(1)
say(f"NOAA aggregated to one row per county: {before:,} rows before, {len(temps):,} after")

# ----------------------------------------------------- join: NOAA onto the table
in_t, in_n = set(table.fips), set(temps.fips)
site = table.merge(temps, on="fips", how="left")
assert len(site) == len(table)
spine_only = table[~table.fips.isin(in_n)]
noaa_only = temps[~temps.fips.isin(in_t)]
say("Join: NOAA temperatures, left join onto the county table, key fips (text, 5 chars, unique both sides)")
say(f"- rows in: {len(table):,} and {len(temps):,}; rows out {len(site):,}; matched {len(in_t & in_n):,}")
say(f"- unmatched in county table: {len(spine_only):,}, by state: "
    + ", ".join(f"{k} {v}" for k, v in spine_only.USPS.value_counts().items()))
say(f"- unmatched in NOAA: {len(noaa_only):,} (e.g. {', '.join(noaa_only.fips.head(3))})")

# ------------------------------------------------------------- tidy for the site
site = site.rename(columns={
    "NAME": "county", "USPS": "state", "POPESTIMATE2024": "population",
    rent_col: "rent", "Median_Household_Income_2022": "income",
    "Unemployment_rate_2023": "unemployment", "CBSA Title": "metro_area",
    "distinct_disasters_ex_covid": "disasters",
})
keep = ["fips", "county", "state", "lat", "lon", "population", "metro_area",
        "rent", "income", "unemployment", "mig_per_1000", "disasters",
        "t_annual"] + MONTHS
site = site[keep]
site["mig_per_1000"] = site["mig_per_1000"].round(2)
site["rent"] = site["rent"].round(0)
site.to_csv(CLEAN / "site_counties.csv", index=False)

complete = site.dropna(subset=["rent", "income", "unemployment", "mig_per_1000", "t_annual"])
say(f"site_counties.csv: {len(site):,} rows, {site.shape[1]} columns; "
    f"{len(complete):,} counties have every factor")
b = site[site.fips == "05007"].iloc[0]
say(f"Benton County, AR check: annual mean {b.t_annual} F, January {b.t01} F, July {b.t07} F")
(OUT / "site_data_build_log.md").write_text("# Site data build log\n\n" + "\n".join(report) + "\n")

with open(OUT / "cleaning_log.md", "w") as fh:
    fh.write("# Cleaning log\n\n")
    fh.write(f"- NOAA monthly temperature (t01-t12): code {MISSING_CODE} 'not available' "
             f"set to missing; {code_cells:,} cells in the 2015-2024 rows affected\n")
