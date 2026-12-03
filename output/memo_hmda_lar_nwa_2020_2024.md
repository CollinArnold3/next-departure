# Data memo: hmda_lar_nwa_2020_2024 (loan file)

## Source and pull date
Public HMDA loan/application register (LAR) for Benton (05007) and Washington (05143) counties, Arkansas, from the course repository at https://raw.githubusercontent.com/canpacheco/fda-data/main/raw/hmda_lar_nwa_2020_2024.csv.gz. Pulled 2026-10-27 and saved unchanged as `data_raw/hmda_lar_nwa_2020_2024_2026-10-27.csv.gz` (6,932,846 bytes, SHA-256 4c93aa20…7bb6, recorded in `data_raw/manifest.csv`).

## Rows and unit of observation
179,193 rows and 99 columns. One row is one loan application or purchased loan that one lender (identified by `lei`, 905 lenders) reported for one calendar year. A denied or withdrawn application is a row, so a row is not "one loan". No column identifies a row: the most varied column (`total_loan_costs`) has 70,887 distinct values.

## Period
`activity_year` runs 2020 to 2024 with no year skipped: 46,401 / 47,646 / 31,857 / 25,220 / 28,069 rows. The file has no date column, only the year.

## Missing and duplicates
47 of 99 columns have blanks. Most are the optional second to fifth slots of the ethnicity, race, AUS and denial-reason columns (95 to 100% blank). Among the substantive columns: `interest_rate` 49,540 blank (27.6%), `loan_to_value_ratio` 62,569 (34.9%), `debt_to_income_ratio` 62,593 (34.9%), `property_value` 38,863 (21.7%), `income` 28,871 (16.1%). Placeholders that are not blanks and are not counted above: the word Exempt in 14 columns (6,470 rows in `interest_rate`), the code 1111 in coded columns, 8888 in 23,702 `applicant_age` rows, and 8888 in 17,514 and 9999 in 85,942 `co-applicant_age` rows. 521 rows repeat an earlier row exactly (369 groups, 890 rows in all); no single column can tell a repeat from a second, identical loan.

## Caveats
- Identifier columns (`county_code`, `census_tract`, `lei`, `state_code`) must be read as text; `county_code` is 05007 or 05143 and `census_tract` is 11 characters.
- `interest_rate` and 13 other columns load as text because they contain Exempt. Exempt rows come from lenders allowed to omit the field, so they are not a random sample of loans and must not be read as 0.
- Age and debt-to-income are brackets (and, for debt-to-income, whole numbers 36 to 49 mixed in), so they have counts and shares but no mean. 8888 and 9999 are codes, not ages.
- Every `loan_amount` ends in 5000 (minimum 5,000), so amounts are interval midpoints and not exact dollars. `income` has a median of 95 and a maximum of 405,093, which fits thousands of dollars (unit taken from the Week 9 sheet, not yet checked against the regulator's page).
- 1,457 rows report an income of zero or less, 3,557 rows report a loan-to-value ratio above 100 (largest 39,210.98), 110 rows have a blank `state_code` and 169 a blank `census_tract`. These are reported values; nothing has been corrected.
- Nothing has been cleaned yet. Row counts above are for the raw file.
