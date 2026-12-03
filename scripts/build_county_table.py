"""Rebuild data_clean/county_table.csv from the files in data_raw.

Follows the Week 10 lab (joins 1 to 6) and adds the two Week 11 columns,
rent_share and mig_per_1000, but reads Zillow and FEMA from the files
downloaded straight from zillow.com and fema.gov (the *_live files), not
the course snapshots. Raw files are only read, never changed.

Run from the project folder:
    .venv/bin/python scripts/build_county_table.py
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data_raw"
CLEAN = ROOT / "data_clean"
OUT = ROOT / "output"

log_lines = []


def say(text=""):
    print(text)
    log_lines.append(text)


def join_report(name, spine, other, key, result, how="left"):
    """Report rows in, rows out, matched, and unmatched on each side."""
    in_spine = set(spine[key])
    in_other = set(other[key])
    matched = len(in_spine & in_other)
    spine_only = spine[~spine[key].isin(in_other)]
    other_only = other[~other[key].isin(in_spine)]
    say(f"### {name}")
    say(f"- key: `{key}` (text, five characters) on both sides; "
        f"unique on spine: {spine[key].is_unique}, unique on other: {other[key].is_unique}")
    say(f"- kind: {how} join onto the spine")
    say(f"- rows in: spine {len(spine):,}, other {len(other):,}; rows out: {len(result):,}; "
        f"rows matched: {matched:,}")
    say(f"- unmatched on spine: {len(spine_only):,} "
        f"(e.g. {', '.join((spine_only['NAME'] + ' ' + spine_only['USPS']).head(3)) or 'none'})")
    label = other.columns[1] if len(other.columns) > 1 else key
    say(f"- unmatched on other side: {len(other_only):,} "
        f"(e.g. {', '.join(other_only[key].head(3) + ' ' + other_only[label].astype(str).head(3)) or 'none'})")
    assert len(result) == len(spine), f"{name}: row count changed"
    say()


# ---------------------------------------------------------------- spine
gaz = pd.read_csv(RAW / "2025_Gaz_counties_national.zip", sep="|", dtype=str)
gaz.columns = gaz.columns.str.strip()
table = gaz[["GEOID", "USPS", "NAME", "INTPTLAT", "INTPTLONG"]].rename(
    columns={"GEOID": "fips", "INTPTLAT": "lat", "INTPTLONG": "lon"})
table[["lat", "lon"]] = table[["lat", "lon"]].astype(float)
say("# County table build log\n")
say(f"Spine: 2025 county gazetteer, {len(table):,} rows, key `fips`.\n")

# ---------------------------------------------------- join 1: population
pop_all = pd.read_csv(RAW / "co-est2024-alldata.csv", dtype=str, encoding="latin-1")
pop = pop_all[pop_all["SUMLEV"] == "050"].copy()
say(f"Population file: filter to SUMLEV 050, {len(pop_all):,} rows before, {len(pop):,} after.")
pop["fips"] = pop["STATE"] + pop["COUNTY"]
pop_cols = ["POPESTIMATE2024", "NPOPCHG2024", "BIRTHS2024", "DEATHS2024",
            "DOMESTICMIG2024", "INTERNATIONALMIG2024"]
pop = pop[["fips", "CTYNAME"] + pop_cols]
for c in pop_cols:
    pop[c] = pd.to_numeric(pop[c])
new = table.merge(pop.drop(columns="CTYNAME"), on="fips", how="left")
join_report("Join 1: population", table, pop, "fips", new)
table = new

# ------------------------------------------- join 2: income, unemployment
usda = pd.read_excel(RAW / "Unemployment2023.xlsx", header=4, dtype={"FIPS_Code": str})
usda["FIPS_Code"] = usda["FIPS_Code"].str.zfill(5)
is_us = usda["FIPS_Code"] == "00000"
is_state = usda["FIPS_Code"].str.endswith("000") & ~is_us
usda_cty = usda[~is_us & ~is_state].copy()
say(f"USDA file: {is_us.sum()} United States row, {is_state.sum()} state rows, "
    f"{len(usda_cty):,} county rows.")
usda_cols = ["Metro_2023", "Civilian_labor_force_2023", "Unemployment_rate_2023",
             "Median_Household_Income_2022"]
usda_cty = usda_cty[["FIPS_Code", "Area_Name"] + usda_cols].rename(columns={"FIPS_Code": "fips"})
for c in usda_cols:
    usda_cty[c] = pd.to_numeric(usda_cty[c])
new = table.merge(usda_cty.drop(columns="Area_Name"), on="fips", how="left")
join_report("Join 2: income and unemployment (USDA ERS)", table, usda_cty, "fips", new)
table = new

# ------------------------------------------------------- join 3: rent
z = pd.read_csv(RAW / "zillow_zori_county_live.csv").copy()
last_month = z.columns[-1]
RENT = "rent_" + last_month[:7].replace("-", "_")
z["fips"] = (z["StateCodeFIPS"].astype(int).astype(str).str.zfill(2)
             + z["MunicipalCodeFIPS"].astype(int).astype(str).str.zfill(3))
assert z["fips"].is_unique
z = z[["fips", "RegionName", last_month]].rename(columns={last_month: RENT})
say(f"Zillow file: {len(z):,} rows, key unique; last month column {last_month} renamed {RENT}.")
new = table.merge(z.drop(columns="RegionName"), on="fips", how="left")
join_report("Join 3: rent (Zillow ZORI)", table, z, "fips", new)
table = new

# ---------------------------------- join 4: FEMA, aggregated to one per county
f = pd.read_csv(RAW / "fema_declarations_live.csv")
f["fips"] = (f["fipsStateCode"].astype(int).astype(str).str.zfill(2)
             + f["fipsCountyCode"].astype(int).astype(str).str.zfill(3))
statewide = f["fipsCountyCode"].astype(int) == 0
fc = f[~statewide]
say(f"FEMA file: {len(f):,} rows; {statewide.sum():,} statewide rows (county code 000) set aside; "
    f"{len(fc):,} county rows, {fc['fips'].nunique():,} distinct county keys.")
agg = (fc.groupby("fips")
         .agg(declaration_rows=("disasterNumber", "size"),
              distinct_disasters=("disasterNumber", "nunique"),
              latest_declaration=("declarationDate", "max"),
              distinct_disasters_ex_covid=("disasterNumber",
                  lambda d: d[fc.loc[d.index, "incidentType"] != "Biological"].nunique()))
         .reset_index())
agg["latest_declaration"] = agg["latest_declaration"].str[:10]
say(f"FEMA aggregated to one row per county key: {len(fc):,} rows before, {len(agg):,} after.")
new = table.merge(agg, on="fips", how="left")
cnt = ["declaration_rows", "distinct_disasters", "distinct_disasters_ex_covid"]
new[cnt] = new[cnt].fillna(0).astype(int)
join_report("Join 4: disaster declarations (FEMA, aggregated)", table, agg, "fips", new)
table = new

# ------------------------------------------- join 5: metro area crosswalk
cbsa = pd.read_excel(RAW / "list1_2023.xlsx", header=2, dtype=str)
before = len(cbsa)
cbsa = cbsa[cbsa["FIPS State Code"].notna() & cbsa["FIPS County Code"].notna()].copy()
say(f"CBSA list: note rows dropped, {before:,} rows before, {len(cbsa):,} after.")
cbsa["fips"] = cbsa["FIPS State Code"].str.zfill(2) + cbsa["FIPS County Code"].str.zfill(3)
cbsa = cbsa[["fips", "CBSA Title", "Metropolitan/Micropolitan Statistical Area",
             "Central/Outlying County"]]
new = table.merge(cbsa, on="fips", how="left")
join_report("Join 5: metro area (Census CBSA list, 2023)", table, cbsa, "fips", new)
table = new

# --------------------------------------- join 6: state population, many-to-one
st = pop_all[pop_all["SUMLEV"] == "040"][["STATE", "POPESTIMATE2024"]].copy()
st = st.rename(columns={"STATE": "state_fips", "POPESTIMATE2024": "state_population"})
st["state_population"] = pd.to_numeric(st["state_population"])
table["state_fips"] = table["fips"].str[:2]
new = table.merge(st, on="state_fips", how="left")
new["county_share_of_state"] = new["POPESTIMATE2024"] / new["state_population"] * 100
spine_unmatched = new["state_population"].isna().sum()
say("### Join 6: state population (many-to-one on the first two characters)")
say(f"- rows in: spine {len(table):,}, states {len(st)}; rows out: {len(new):,}; "
    f"spine rows unmatched: {spine_unmatched} "
    f"({', '.join(sorted(new.loc[new['state_population'].isna(), 'USPS'].unique()))}); "
    f"state rows unmatched: {(~st['state_fips'].isin(table['state_fips'])).sum()}")
assert len(new) == len(table)
say()
table = new.drop(columns="state_fips")

# ---------------------------------------------------- Week 11 columns
table["rent_share"] = 12 * table[RENT] / table["Median_Household_Income_2022"] * 100
table["mig_per_1000"] = table["DOMESTICMIG2024"] / table["POPESTIMATE2024"] * 1000

# --------------------------------------------------------- save, report
CLEAN.mkdir(exist_ok=True)
table.to_csv(CLEAN / "county_table.csv", index=False)

say("## Result")
say(f"- data_clean/county_table.csv: {len(table):,} rows, {table.shape[1]} columns")
say(f"- control total, POPESTIMATE2024: {table['POPESTIMATE2024'].sum():,.0f}")
blanks = table.isna().sum()
say("- blank cells by column: " + ", ".join(f"{c} {n:,}" for c, n in blanks.items() if n))
benton = table[table["fips"] == "05007"].iloc[0]
say(f"- Benton County, AR: population {benton['POPESTIMATE2024']:,.0f}, "
    f"income ${benton['Median_Household_Income_2022']:,.0f}, "
    f"unemployment {benton["Unemployment_rate_2023"]:.1f}%, rent ${benton[RENT]:,.0f}, "
    f"rent share {benton['rent_share']:.1f}%, distinct disasters {benton['distinct_disasters']}, "
    f"area {benton['CBSA Title']}")

OUT.mkdir(exist_ok=True)
(OUT / "county_table_build_log.md").write_text("\n".join(log_lines) + "\n")
