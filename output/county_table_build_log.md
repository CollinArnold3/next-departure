# County table build log

Spine: 2025 county gazetteer, 3,222 rows, key `fips`.

Population file: filter to SUMLEV 050, 3,195 rows before, 3,144 after.
### Join 1: population
- key: `fips` (text, five characters) on both sides; unique on spine: True, unique on other: True
- kind: left join onto the spine
- rows in: spine 3,222, other 3,144; rows out: 3,222; rows matched: 3,144
- unmatched on spine: 78 (e.g. Adjuntas Municipio PR, Aguada Municipio PR, Aguadilla Municipio PR)
- unmatched on other side: 0 (e.g. none)

USDA file: 1 United States row, 52 state rows, 3,233 county rows.
### Join 2: income and unemployment (USDA ERS)
- key: `fips` (text, five characters) on both sides; unique on spine: True, unique on other: True
- kind: left join onto the spine
- rows in: spine 3,222, other 3,233; rows out: 3,222; rows matched: 3,221
- unmatched on spine: 1 (e.g. Kalawao County HI)
- unmatched on other side: 12 (e.g. 02201 Prince of Wales-Outer Ketchikan Census Area, AK, 02232 Skagway-Hoonah-Angoon Census Area, AK, 02261 Valdez-Cordova Census Area, AK)

Zillow file: 1,400 rows, key unique; last month column 2026-10-31 renamed rent_2026_10.
### Join 3: rent (Zillow ZORI)
- key: `fips` (text, five characters) on both sides; unique on spine: True, unique on other: True
- kind: left join onto the spine
- rows in: spine 3,222, other 1,400; rows out: 3,222; rows matched: 1,392
- unmatched on spine: 1,830 (e.g. Barbour County AL, Bibb County AL, Bullock County AL)
- unmatched on other side: 8 (e.g. 09001 Fairfield County, 09003 Hartford County, 09009 New Haven County)

FEMA file: 26,326 rows; 924 statewide rows (county code 000) set aside; 25,402 county rows, 3,238 distinct county keys.
FEMA aggregated to one row per county key: 25,402 rows before, 3,238 after.
### Join 4: disaster declarations (FEMA, aggregated)
- key: `fips` (text, five characters) on both sides; unique on spine: True, unique on other: True
- kind: left join onto the spine
- rows in: spine 3,222, other 3,238; rows out: 3,222; rows matched: 3,210
- unmatched on spine: 12 (e.g. Chugach Census Area AK, Copper River Census Area AK, Capitol Planning Region CT)
- unmatched on other side: 28 (e.g. 02201 6, 02261 4, 02270 6)

CBSA list: note rows dropped, 1,918 rows before, 1,915 after.
### Join 5: metro area (Census CBSA list, 2023)
- key: `fips` (text, five characters) on both sides; unique on spine: True, unique on other: True
- kind: left join onto the spine
- rows in: spine 3,222, other 1,915; rows out: 3,222; rows matched: 1,915
- unmatched on spine: 1,307 (e.g. Bullock County AL, Butler County AL, Cherokee County AL)
- unmatched on other side: 0 (e.g. none)

### Join 6: state population (many-to-one on the first two characters)
- rows in: spine 3,222, states 51; rows out: 3,222; spine rows unmatched: 78 (PR); state rows unmatched: 0

## Result
- data_clean/county_table.csv: 3,222 rows, 27 columns
- control total, POPESTIMATE2024: 340,110,988
- blank cells by column: POPESTIMATE2024 78, NPOPCHG2024 78, BIRTHS2024 78, DEATHS2024 78, DOMESTICMIG2024 78, INTERNATIONALMIG2024 78, Metro_2023 1, Civilian_labor_force_2023 10, Unemployment_rate_2023 10, Median_Household_Income_2022 79, rent_2026_10 1,830, latest_declaration 12, CBSA Title 1,307, Metropolitan/Micropolitan Statistical Area 1,307, Central/Outlying County 1,307, state_population 78, county_share_of_state 78, rent_share 1,830, mig_per_1000 78
- Benton County, AR: population 321,566, income $86,374, unemployment 2.4%, rent $1,579, rent share 21.9%, distinct disasters 8, area Fayetteville-Springdale-Rogers, AR
