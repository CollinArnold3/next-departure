# Site data build log

county_table.csv: 3,222 rows, 27 columns; rent column rent_2026_10
NOAA file: 413,364 rows (one county-year each), years 1895 to 2026
Filter to 2015-2024: 31,420 rows kept
Cleaning: monthly temperature, code -99.99 (not available) -> missing, 0 cells
NOAA aggregated to one row per county: 31,420 rows before, 3,142 after
Join: NOAA temperatures, left join onto the county table, key fips (text, 5 chars, unique both sides)
- rows in: 3,222 and 3,142; rows out 3,222; matched 3,133
- unmatched in county table: 89, by state: PR 78, CT 9, DC 1, VA 1
- unmatched in NOAA: 9 (e.g. 09001, 09003, 09005)
CBP 2023 file: 1,100,961 rows; filter to NAICS 52 (finance and insurance): 3,072 rows
- noise flags on employment: G 1,180, H 1,161, J 681 (G low, H moderate, J high noise)
Join: CBP finance onto the table, key fips; rows 3,222 in, 3,222 out; matched 3,022; CBP rows unmatched 0
- 122 counties with a population and no finance row set to 0 finance jobs
Age file: 18,864 rows; filter to YEAR 6 (July 1, 2024): 3,144 rows
Join: age shares onto the table, key fips; rows 3,222 in, 3,222 out; matched 3,144; age rows unmatched 0
site_counties.csv: 3,222 rows, 30 columns; 1,391 counties have every factor
Benton County, AR check: annual mean 59.1 F, January 36.9 F, July 79.4 F; finance jobs 4,300 (13.37 per 1,000); aged 25-34 14.94%
sources_manifest.csv: 14 downloads recorded
