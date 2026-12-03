## PULL REPORT FILERS: 2527 rows x 4 columns
- activity_year | whole number | '2020' | distinct=5 | blank=0
- lei | text | '5493000YNV8IX4VD3X12' | distinct=905 | blank=0
- name | text | 'VANDERBILT MORTGAGE AND FINANCE, INC.' | distinct=984 | blank=0
- count | whole number | '245' | distinct=352 | blank=0

## PULL REPORT CODES: 45 rows x 3 columns
- field | text | 'loan_type' | distinct=7 | blank=0
- code | whole number | '1' | distinct=16 | blank=0
- label | text | 'Conventional' | distinct=43 | blank=0

## 1. Rows and columns
179193 rows, 99 columns

## 3. Key column
max distinct values in any single column: total_loan_costs = 70887 (rows 179193); columns unique per row: []
county_code values: ['05007', '05143']; lengths {5: 179193}
census_tract lengths: {11: 179024, 0: 169}; leading zero kept in 179024 rows
census_tract first 5 chars == county_code in all non-blank rows: True
lei lengths: {20: 179193}; distinct lei 905
state_code values: {'AR': 179083, '': 110}

## 4. Column table
| # | column | type | example |
|--|--|--|--|
| 1 | activity_year | whole number | 2020 |
| 2 | lei | text | 5493000NYUJT9UC6G261 |
| 3 | derived_msa-md | text | 22220 |
| 4 | state_code | text | AR |
| 5 | county_code | text | 05143 |
| 6 | census_tract | text | 05143010508 |
| 7 | conforming_loan_limit | text | C |
| 8 | derived_loan_product_type | text | Conventional:First Lien |
| 9 | derived_dwelling_category | text | Single Family (1-4 Units):Site-Built |
| 10 | derived_ethnicity | text | Not Hispanic or Latino |
| 11 | derived_race | text | White |
| 12 | derived_sex | text | Female |
| 13 | action_taken | whole number | 1 |
| 14 | purchaser_type | whole number | 1 |
| 15 | preapproval | whole number | 2 |
| 16 | loan_type | whole number | 1 |
| 17 | loan_purpose | whole number | 1 |
| 18 | lien_status | whole number | 1 |
| 19 | reverse_mortgage | whole number | 2 |
| 20 | open-end_line_of_credit | whole number | 2 |
| 21 | business_or_commercial_purpose | whole number | 2 |
| 22 | loan_amount | whole number | 245000.0 |
| 23 | loan_to_value_ratio | text | 80.0 |
| 24 | interest_rate | text | 3.375 |
| 25 | rate_spread | text | 0.061 |
| 26 | hoepa_status | whole number | 2 |
| 27 | total_loan_costs | text | 2636.8 |
| 28 | total_points_and_fees | text | 1092.03 |
| 29 | origination_charges | text | 1250.0 |
| 30 | discount_points | text | 421.79 |
| 31 | lender_credits | text | 2078.5 |
| 32 | loan_term | text | 360 |
| 33 | prepayment_penalty_term | text | Exempt |
| 34 | intro_rate_period | text | 13 |
| 35 | negative_amortization | whole number | 2 |
| 36 | interest_only_payment | whole number | 2 |
| 37 | balloon_payment | whole number | 2 |
| 38 | other_nonamortizing_features | whole number | 2 |
| 39 | property_value | text | 305000 |
| 40 | construction_method | whole number | 1 |
| 41 | occupancy_type | whole number | 1 |
| 42 | manufactured_home_secured_property_type | whole number | 3 |
| 43 | manufactured_home_land_property_interest | whole number | 5 |
| 44 | total_units | text | 1 |
| 45 | multifamily_affordable_units | text | Exempt |
| 46 | income | whole number | 52 |
| 47 | debt_to_income_ratio | text | 30%-<36% |
| 48 | applicant_credit_score_type | whole number | 3 |
| 49 | co-applicant_credit_score_type | whole number | 10 |
| 50 | applicant_ethnicity-1 | whole number | 2 |
| 51 | applicant_ethnicity-2 | whole number | 11 |
| 52 | applicant_ethnicity-3 | whole number | 14 |
| 53 | applicant_ethnicity-4 | whole number | 12 |
| 54 | applicant_ethnicity-5 | whole number | 13 |
| 55 | co-applicant_ethnicity-1 | whole number | 5 |
| 56 | co-applicant_ethnicity-2 | whole number | 11 |
| 57 | co-applicant_ethnicity-3 | whole number | 13 |
| 58 | co-applicant_ethnicity-4 | whole number | 12 |
| 59 | co-applicant_ethnicity-5 | whole number | 13 |
| 60 | applicant_ethnicity_observed | whole number | 2 |
| 61 | co-applicant_ethnicity_observed | whole number | 4 |
| 62 | applicant_race-1 | whole number | 5 |
| 63 | applicant_race-2 | whole number | 21 |
| 64 | applicant_race-3 | whole number | 24 |
| 65 | applicant_race-4 | whole number | 5 |
| 66 | applicant_race-5 | whole number | 27 |
| 67 | co-applicant_race-1 | whole number | 8 |
| 68 | co-applicant_race-2 | whole number | 23 |
| 69 | co-applicant_race-3 | whole number | 24 |
| 70 | co-applicant_race-4 | whole number | 23 |
| 71 | co-applicant_race-5 | whole number | 4 |
| 72 | applicant_race_observed | whole number | 2 |
| 73 | co-applicant_race_observed | whole number | 4 |
| 74 | applicant_sex | whole number | 2 |
| 75 | co-applicant_sex | whole number | 5 |
| 76 | applicant_sex_observed | whole number | 2 |
| 77 | co-applicant_sex_observed | whole number | 4 |
| 78 | applicant_age | text | 25-34 |
| 79 | co-applicant_age | text | 9999 |
| 80 | applicant_age_above_62 | text | No |
| 81 | co-applicant_age_above_62 | text | Yes |
| 82 | submission_of_application | whole number | 1 |
| 83 | initially_payable_to_institution | whole number | 1 |
| 84 | aus-1 | whole number | 1 |
| 85 | aus-2 | whole number | 2 |
| 86 | aus-3 | whole number | 1 |
| 87 | aus-4 | whole number | 1 |
| 88 | aus-5 | whole number | 1 |
| 89 | denial_reason-1 | whole number | 10 |
| 90 | denial_reason-2 | whole number | 1 |
| 91 | denial_reason-3 | whole number | 9 |
| 92 | denial_reason-4 | whole number | 9 |
| 93 | tract_population | whole number | 6641 |
| 94 | tract_minority_population_percent | decimal | 17.83 |
| 95 | ffiec_msa_md_median_family_income | whole number | 69000 |
| 96 | tract_to_msa_income_percentage | decimal | 114.98 |
| 97 | tract_owner_occupied_units | whole number | 1721 |
| 98 | tract_one_to_four_family_homes | whole number | 2725 |
| 99 | tract_median_age_of_housing_units | whole number | 22 |

type counts: {'whole number': 67, 'text': 30, 'decimal': 2}
date-like columns stored as text: none (the only time field is activity_year, a whole number)

## 5. Period
first 2020 last 2024; years present [2020, 2021, 2022, 2023, 2024]; skipped []
rows per year: {2020: 46401, 2021: 47646, 2022: 31857, 2023: 25220, 2024: 28069} sum 179193

## 6. Missing by column (blank only)
columns with at least one blank: 47 of 99
| column | blank | share |
|--|--|--|
| co-applicant_ethnicity-4 | 179192 | 100.0% |
| co-applicant_ethnicity-5 | 179192 | 100.0% |
| applicant_ethnicity-4 | 179191 | 100.0% |
| applicant_ethnicity-5 | 179191 | 100.0% |
| co-applicant_race-5 | 179188 | 100.0% |
| applicant_race-5 | 179182 | 100.0% |
| co-applicant_race-4 | 179180 | 100.0% |
| co-applicant_ethnicity-3 | 179149 | 100.0% |
| applicant_race-4 | 179145 | 100.0% |
| denial_reason-4 | 179143 | 100.0% |
| applicant_ethnicity-3 | 179097 | 99.9% |
| co-applicant_race-3 | 179037 | 99.9% |
| aus-5 | 178889 | 99.8% |
| aus-4 | 178816 | 99.8% |
| denial_reason-3 | 178697 | 99.7% |
| applicant_race-3 | 178659 | 99.7% |
| aus-3 | 177779 | 99.2% |
| co-applicant_race-2 | 176827 | 98.7% |
| co-applicant_ethnicity-2 | 175983 | 98.2% |
| denial_reason-2 | 175647 | 98.0% |
| aus-2 | 174333 | 97.3% |
| total_points_and_fees | 172420 | 96.2% |
| multifamily_affordable_units | 172365 | 96.2% |
| applicant_race-2 | 170901 | 95.4% |
| applicant_ethnicity-2 | 170539 | 95.2% |
| prepayment_penalty_term | 170291 | 95.0% |
| intro_rate_period | 149686 | 83.5% |
| lender_credits | 136641 | 76.3% |
| discount_points | 129710 | 72.4% |
| co-applicant_age_above_62 | 103456 | 57.7% |
| rate_spread | 78915 | 44.0% |
| total_loan_costs | 71272 | 39.8% |
| origination_charges | 70967 | 39.6% |
| debt_to_income_ratio | 62593 | 34.9% |
| loan_to_value_ratio | 62569 | 34.9% |
| interest_rate | 49540 | 27.6% |
| property_value | 38863 | 21.7% |
| income | 28871 | 16.1% |
| applicant_age_above_62 | 23702 | 13.2% |
| loan_term | 1202 | 0.7% |
| conforming_loan_limit | 819 | 0.5% |
| census_tract | 169 | 0.1% |
| state_code | 110 | 0.1% |
| applicant_ethnicity-1 | 57 | 0.0% |
| applicant_race-1 | 19 | 0.0% |
| co-applicant_ethnicity-1 | 17 | 0.0% |
| co-applicant_race-1 | 6 | 0.0% |

placeholder values that are NOT blank (not counted above):
- reverse_mortgage: {'1111': 6471}
- open-end_line_of_credit: {'1111': 6471}
- business_or_commercial_purpose: {'1111': 6470}
- loan_to_value_ratio: {'Exempt': 6469}
- interest_rate: {'Exempt': 6470}
- rate_spread: {'Exempt': 6470}
- total_loan_costs: {'Exempt': 6470}
- total_points_and_fees: {'Exempt': 6470}
- origination_charges: {'Exempt': 6470, '1111': 2}
- discount_points: {'Exempt': 6470, '1111': 1}
- lender_credits: {'Exempt': 6470}
- loan_term: {'Exempt': 6470}
- prepayment_penalty_term: {'Exempt': 6472}
- intro_rate_period: {'Exempt': 6469}
- negative_amortization: {'1111': 6471}
- interest_only_payment: {'1111': 6471}
- balloon_payment: {'1111': 6471}
- other_nonamortizing_features: {'1111': 6471}
- property_value: {'Exempt': 6470}
- manufactured_home_secured_property_type: {'1111': 6468}
- manufactured_home_land_property_interest: {'1111': 6503}
- multifamily_affordable_units: {'Exempt': 6467}
- income: {'9999': 1}
- debt_to_income_ratio: {'Exempt': 6467}
- applicant_credit_score_type: {'1111': 6470}
- co-applicant_credit_score_type: {'1111': 6470}
- applicant_age: {'8888': 23702}
- co-applicant_age: {'8888': 17514, '9999': 85942}
- submission_of_application: {'1111': 6473}
- initially_payable_to_institution: {'1111': 6473}
- aus-1: {'1111': 6474}
- denial_reason-1: {'1111': 4458}

## 7. Duplicates
exact duplicate rows (repeats of an earlier row): 521; rows in duplicated groups: 890; groups: 369
key duplicates: no single column is unique; most distinct column is total_loan_costs with 70887; lei repeated across 178288 rows

## 8. Numeric columns (measures)
| column | type | non-numeric/blank excluded | min | median | mean | max |
|--|--|--|--|--|--|--|
| loan_amount | whole number | 0 | 5,000 | 2.15e+05 | 2.577e+05 | 4.50005e+08 |
| income | whole number | 28871 | -3,038 | 95 | 148.6 | 405,093 |
| tract_population | whole number | 0 | 0 | 5,483 | 5,887 | 14,823 |
| tract_minority_population_percent | decimal | 0 | 0 | 21.39 | 25.02 | 85.67 |
| ffiec_msa_md_median_family_income | whole number | 0 | 6.9e+04 | 7.12e+04 | 7.947e+04 | 94,400 |
| tract_to_msa_income_percentage | decimal | 0 | 0 | 111.5 | 115.7 | 289.24 |
| tract_owner_occupied_units | whole number | 0 | 0 | 1,419 | 1,400 | 2,686 |
| tract_one_to_four_family_homes | whole number | 0 | 0 | 2,016 | 2,027 | 3,584 |
| tract_median_age_of_housing_units | whole number | 0 | 0 | 23 | 23.15 | 64 |

numeric-typed columns skipped as codes (counts in check 9): action_taken, purchaser_type, preapproval, loan_type, loan_purpose, lien_status, reverse_mortgage, open-end_line_of_credit, business_or_commercial_purpose, hoepa_status, negative_amortization, interest_only_payment, balloon_payment, other_nonamortizing_features, construction_method, occupancy_type, manufactured_home_secured_property_type, manufactured_home_land_property_interest, applicant_credit_score_type, co-applicant_credit_score_type, applicant_ethnicity-1, applicant_ethnicity-2, applicant_ethnicity-3, applicant_ethnicity-4, applicant_ethnicity-5, co-applicant_ethnicity-1, co-applicant_ethnicity-2, co-applicant_ethnicity-3, co-applicant_ethnicity-4, co-applicant_ethnicity-5, applicant_ethnicity_observed, co-applicant_ethnicity_observed, applicant_race-1, applicant_race-2, applicant_race-3, applicant_race-4, applicant_race-5, co-applicant_race-1, co-applicant_race-2, co-applicant_race-3, co-applicant_race-4, co-applicant_race-5, applicant_race_observed, co-applicant_race_observed, applicant_sex, co-applicant_sex, applicant_sex_observed, co-applicant_sex_observed, submission_of_application, initially_payable_to_institution, aus-1, aus-2, aus-3, aus-4, aus-5, denial_reason-1, denial_reason-2, denial_reason-3, denial_reason-4

text columns holding numbers plus the word Exempt (stats need conversion; not done here):
- loan_to_value_ratio: Exempt=6469, blank=62569, numbers=110155, min 0.9, median 79.98, mean 75.87, max 39211
- interest_rate: Exempt=6470, blank=49540, numbers=123183, min 0, median 3.75, mean 4.598, max 15.5
- rate_spread: Exempt=6470, blank=78915, numbers=93808, min -8.2, median 0.296, mean 0.4573, max 14.468
- total_loan_costs: Exempt=6470, blank=71272, numbers=101451, min 0, median 3313.33, mean 4548, max 213347
- total_points_and_fees: Exempt=6470, blank=172420, numbers=303, min 0, median 2125.1, mean 2266, max 12098.8
- origination_charges: Exempt=6470, blank=70967, numbers=101756, min 0, median 1195, mean 2044, max 49544.5
- discount_points: Exempt=6470, blank=129710, numbers=43013, min 0.015, median 1584.55, mean 2539, max 47354.5
- lender_credits: Exempt=6470, blank=136641, numbers=36082, min 0.01, median 397.95, mean 870.6, max 287284
- loan_term: Exempt=6470, blank=1202, numbers=171521, min 2, median 360, mean 315.1, max 643
- prepayment_penalty_term: Exempt=6472, blank=170291, numbers=2430, min 0, median 24, mean 28.17, max 60
- intro_rate_period: Exempt=6469, blank=149686, numbers=23038, min 1, median 1, mean 25.51, max 360
- property_value: Exempt=6470, blank=38863, numbers=133860, min 5000, median 305000, mean 3.934e+05, max 1.50005e+08
- multifamily_affordable_units: Exempt=6467, blank=172365, numbers=361, min 0, median 0, mean 5.867, max 100
- debt_to_income_ratio: Exempt=6467, mixes brackets/words (not a plain number)

## 9. Value counts (columns with fewer than 60 distinct values)
- conforming_loan_limit [text]: C=175058; NC=3316; (blank)=819
- derived_loan_product_type [text]: Conventional:First Lien=119108; FHA:First Lien=21470; Conventional:Subordinate Lien=21086; VA:First Lien=13929; FSA/RHS:First Lien=3572; FHA:Subordinate Lien=26; FSA/RHS:Subordinate Lien=1; VA:Subordinate Lien=1
- derived_dwelling_category [text]: Single Family (1-4 Units):Site-Built=174224; Single Family (1-4 Units):Manufactured=4150; Multifamily:Site-Built=807; Multifamily:Manufactured=12
- derived_ethnicity [text]: Not Hispanic or Latino=115488; Ethnicity Not Available=43357; Hispanic or Latino=16715; Joint=3576; Free Form Text Only=57
- derived_race [text]: White=117341; Race Not Available=44575; Asian=8905; Joint=3881; Black or African American=2293; American Indian or Alaska Native=1650; Native Hawaiian or Other Pacific Islander=398; 2 or more minority races=131; Free Form Text Only=19
- derived_sex [text]: Joint=65029; Male=50477; Sex Not Available=33999; Female=29688
- action_taken [whole number]: 1=103698; 4=23992; 6=21555; 3=18484; 5=7855; 2=3453; 8=141; 7=15
- purchaser_type [whole number]: 0=89739; 1=25396; 3=18538; 71=17087; 2=16783; 6=6274; 9=3258; 5=866; 72=684; 8=566; 4=2
- preapproval [whole number]: 2=177153; 1=2040
- loan_type [whole number]: 1=140194; 2=21496; 3=13930; 4=3573
- loan_purpose [whole number]: 1=90075; 31=42491; 32=24483; 4=11450; 2=9987; 5=707
- lien_status [whole number]: 1=158079; 2=21114
- reverse_mortgage [whole number]: 2=172418; 1111=6471; 1=304
- open-end_line_of_credit [whole number]: 2=155579; 1=17143; 1111=6471
- business_or_commercial_purpose [whole number]: 2=164123; 1=8600; 1111=6470
- hoepa_status [whole number]: 2=110286; 3=68884; 1=23
- prepayment_penalty_term [text]: (blank)=170291; Exempt=6472; 36=1145; 24=1028; 12=188; 2=63; 0=2; 60=2; 21=1; 036=1
- intro_rate_period [text]: (blank)=149686; 1=13831; Exempt=6469; 60=3779; 84=1958; 12=841; 6=697; 120=631; 36=491; 180=144; 00001=83; 2=72; 360=68; 62=67; 72=54; 48=50; 96=49; 3=41; 66=36; 00006=27; 24=16; 63=9; 9=9; 192=8; 13=7; 4=7; 14=5; 121=5; 00084=5; 37=4; 38=4; 5=3; 00120=3; 18=3; 35=3; 11=3; 30=3; 61=2; 15=2; 132=2; 59=2; 240=2; 39=1; 64=1; 74=1; 87=1; 75=1; 97=1; 215=1; 42=1; 16=1; 17=1; 67=1; 7=1
- negative_amortization [whole number]: 2=172675; 1111=6471; 1=47
- interest_only_payment [whole number]: 2=158462; 1=14260; 1111=6471
- balloon_payment [whole number]: 2=166956; 1111=6471; 1=5766
- other_nonamortizing_features [whole number]: 2=172511; 1111=6471; 1=211
- construction_method [whole number]: 1=175031; 2=4162
- occupancy_type [whole number]: 1=160026; 3=15472; 2=3695
- manufactured_home_secured_property_type [whole number]: 3=168690; 1111=6468; 1=2399; 2=1636
- manufactured_home_land_property_interest [whole number]: 5=168661; 1111=6503; 1=3041; 3=559; 4=378; 2=51
- total_units [text]: 1=174274; 2=3450; 5-24=533; 4=397; 3=253; 25-49=97; 50-99=88; >149=68; 100-149=33
- multifamily_affordable_units [text]: (blank)=172365; Exempt=6467; 0=334; 100=15; 2=2; 99=2; 8=1; 98=1; 26=1; 13=1; 75=1; 95=1; 28=1; 73=1
- debt_to_income_ratio [text]: (blank)=62593; 20%-<30%=24933; 30%-<36%=18943; <20%=12375; Exempt=6467; 50%-60%=6144; >60%=4392; 39=3755; 42=3628; 44=3597; 37=3525; 38=3510; 40=3478; 41=3401; 36=3303; 43=3265; 49=2609; 45=2599; 48=2262; 47=2234; 46=2180
- applicant_credit_score_type [whole number]: 9=72125; 1=29456; 3=25903; 2=23170; 8=9657; 11=7860; 1111=6470; 7=3185; 4=609; 12=482; 6=215; 14=31; 5=29; 15=1
- co-applicant_credit_score_type [whole number]: 9=83911; 10=62068; 1=7169; 3=6774; 1111=6470; 2=5185; 11=3545; 8=2933; 7=763; 4=213; 12=119; 6=19; 5=13; 14=10; 15=1
- applicant_ethnicity-1 [whole number]: 2=117520; 4=22220; 3=21137; 1=17177; 14=504; 11=478; 12=85; (blank)=57; 13=15
- applicant_ethnicity-2 [whole number]: (blank)=170539; 11=5846; 14=2134; 12=378; 2=121; 13=112; 1=63
- applicant_ethnicity-3 [whole number]: (blank)=179097; 14=50; 11=20; 12=18; 13=6; 1=1; 2=1
- applicant_ethnicity-4 [whole number]: (blank)=179191; 12=2
- applicant_ethnicity-5 [whole number]: (blank)=179191; 13=2
- co-applicant_ethnicity-1 [whole number]: 5=87429; 2=58238; 4=15205; 3=11153; 1=6709; 11=225; 14=180; 12=28; (blank)=17; 13=9
- co-applicant_ethnicity-2 [whole number]: (blank)=175983; 11=2227; 14=715; 12=169; 2=54; 13=29; 1=16
- co-applicant_ethnicity-3 [whole number]: (blank)=179149; 14=21; 11=9; 12=8; 13=5; 2=1
- co-applicant_ethnicity-4 [whole number]: (blank)=179192; 12=1
- co-applicant_ethnicity-5 [whole number]: (blank)=179192; 13=1
- applicant_ethnicity_observed [whole number]: 2=143171; 3=30755; 1=5267
- co-applicant_ethnicity_observed [whole number]: 4=87429; 2=69060; 3=19929; 1=2775
- applicant_race-1 [whole number]: 5=119394; 6=22356; 7=22219; 2=7730; 3=2681; 1=2673; 21=1260; 4=383; 27=174; 26=65; 44=61; 22=61; 23=57; 25=32; (blank)=19; 24=12; 41=9; 42=4; 43=3
- applicant_race-2 [whole number]: (blank)=170901; 21=4020; 5=1751; 27=715; 22=457; 26=392; 23=278; 25=158; 2=145; 44=134; 24=95; 3=52; 4=30; 41=28; 42=28; 43=7; 1=2
- applicant_race-3 [whole number]: (blank)=178659; 5=80; 26=75; 21=69; 22=54; 23=53; 25=48; 27=47; 24=44; 44=24; 41=14; 4=9; 3=7; 43=5; 42=4; 2=1
- applicant_race-4 [whole number]: (blank)=179145; 5=10; 41=7; 23=7; 44=7; 27=5; 22=4; 24=3; 4=2; 43=1; 42=1; 2=1
- applicant_race-5 [whole number]: (blank)=179182; 5=4; 24=2; 27=1; 41=1; 44=1; 23=1; 42=1
- co-applicant_race-1 [whole number]: 8=87429; 5=60297; 7=15276; 6=11337; 2=2224; 1=1127; 3=881; 21=263; 4=147; 27=63; 23=46; 44=31; 22=24; 26=22; 25=9; 24=6; (blank)=6; 41=3; 43=2
- co-applicant_race-2 [whole number]: (blank)=176827; 21=737; 5=667; 27=270; 26=181; 23=144; 22=126; 25=56; 2=51; 44=47; 24=36; 41=17; 3=13; 4=8; 42=6; 1=5; 43=2
- co-applicant_race-3 [whole number]: (blank)=179037; 26=32; 21=21; 23=21; 5=19; 27=17; 24=13; 22=13; 25=8; 41=5; 44=2; 4=2; 42=1; 3=1; 2=1
- co-applicant_race-4 [whole number]: (blank)=179180; 24=5; 23=2; 5=2; 4=2; 22=1; 26=1
- co-applicant_race-5 [whole number]: (blank)=179188; 4=1; 25=1; 5=1; 44=1; 24=1
- applicant_race_observed [whole number]: 2=143126; 3=30748; 1=5319
- co-applicant_race_observed [whole number]: 4=87429; 2=69040; 3=19957; 1=2767
- applicant_sex [whole number]: 1=98341; 2=46781; 4=22215; 3=11784; 6=72
- co-applicant_sex [whole number]: 5=87466; 2=50213; 1=19880; 4=15205; 3=6383; 6=46
- applicant_sex_observed [whole number]: 2=143096; 3=30727; 1=5370
- co-applicant_sex_observed [whole number]: 4=87466; 2=69024; 3=19908; 1=2795
- applicant_age [text]: 35-44=42982; 25-34=37425; 45-54=31710; 8888=23702; 55-64=20919; 65-74=12407; <25=5724; >74=4324
- co-applicant_age [text]: 9999=85942; 35-44=19781; 25-34=17692; 8888=17514; 45-54=15481; 55-64=11288; 65-74=6707; <25=2787; >74=2001
- applicant_age_above_62 [text]: No=133543; (blank)=23702; Yes=21948
- co-applicant_age_above_62 [text]: (blank)=103456; No=64004; Yes=11733
- submission_of_application [whole number]: 1=142409; 3=21534; 2=8777; 1111=6473
- initially_payable_to_institution [whole number]: 1=140471; 3=26458; 1111=6473; 2=5791
- aus-1 [whole number]: 6=71707; 1=70644; 2=17837; 3=8603; 1111=6474; 4=1833; 7=1144; 5=951
- aus-2 [whole number]: (blank)=174333; 2=1880; 1=1837; 5=584; 7=449; 3=108; 4=2
- aus-3 [whole number]: (blank)=177779; 2=697; 1=410; 5=260; 7=37; 3=10
- aus-4 [whole number]: (blank)=178816; 1=317; 2=57; 3=3
- aus-5 [whole number]: (blank)=178889; 1=278; 2=24; 3=2
- denial_reason-1 [whole number]: 10=156456; 1=6018; 3=5046; 1111=4458; 4=2186; 7=2002; 9=1445; 6=970; 2=319; 5=285; 8=8
- denial_reason-2 [whole number]: (blank)=175647; 3=955; 9=605; 4=590; 1=569; 2=251; 6=238; 5=189; 7=135; 8=14
- denial_reason-3 [whole number]: (blank)=178697; 4=118; 9=113; 3=78; 1=58; 5=54; 6=43; 7=14; 2=14; 8=4
- denial_reason-4 [whole number]: (blank)=179143; 9=20; 6=7; 4=6; 1=5; 3=4; 2=3; 8=3; 5=1; 7=1

## 10. Shape
long: one row per application, with activity_year as a column; no column per period

## Extra checks
loan_amount sum 46,174,395,000; min 5,000; all end in 5000: True
income <= 0: 1457
loan_to_value_ratio > 100: 3557; max 39,210.98
filers columns: ['activity_year', 'lei', 'name', 'count']
lei in loan file but not in filers: 0; lei in filers 905