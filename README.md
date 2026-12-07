# Next Departure

**Where should a finance graduate land?** A Streamlit website that asks nine check-in
questions, turns the answers into weights, and ranks U.S. counties by how well each
one fits: about 1,390 when every factor counts, and up to about 3,130 when rent doesn't (Zillow
publishes rent for fewer counties). Rankings can be shown for the whole country or within one state. A plane flies a little farther across the sky with each answer; the results
arrive on a split-flap departures board.

**Live site: [collinarnold.streamlit.app](https://collinarnold.streamlit.app/)**

Capstone project for FINN 43203, Financial Data Analytics I (Walton College, University of Arkansas).

![The departures board](docs/departures_board.jpg)

## Pages

| Page | What it does |
|---|---|
| **Check-in** | Nine questions, one per factor (how much each matters, 0 to 4 points), plus your home county and ideal temperature. Shows the weight each factor received. |
| **Departures** | Rank within all states or one state; the top 10 on a split-flap board, a chart of your weights, a route map, each county's score broken down by factor, and the full ranking. |
| **Compare** | Pick any two counties: boarding passes, a side-by-side table, factor scores, and monthly temperatures against your ideal. |
| **How this works** | Every source and its date, how answers become weights, the fit score formula, the caveats, and the download record for each data file. |

## Factors

| Factor | Measure | Better | Source | Date |
|---|---|---|---|---|
| Close to home | miles from your home county | lower | Census county gazetteer | 2025 |
| Low rent | typical monthly rent, $ | lower | Zillow Observed Rent Index | October 2026 |
| High local income | median household income, $ | higher | USDA ERS (Census SAIPE) | 2022 |
| Strong job market | unemployment rate, % | lower | USDA ERS (BLS LAUS) | 2023 |
| Finance job scene | finance and insurance jobs per 1,000 residents | higher | Census County Business Patterns, NAICS 52 | 2023 |
| Young professionals | % of residents aged 25 to 34 | higher | Census population by age and sex | July 1, 2024 |
| Where people are moving | net domestic movers per 1,000 residents | higher | Census population estimates | 2024 |
| Your kind of weather | average °F gap between each month and your ideal | lower | NOAA nClimDiv county temperatures | 2015 to 2024 |
| Few disasters | federal disaster declarations, COVID-19 excluded | lower | FEMA OpenFEMA | 2015 to 2026 |

**Fit score.** Each factor becomes a percentile score from 0 (worst county) to 100 (best).
Each factor's weight is its points divided by the total points, and the fit score is the
weighted sum of the percentile scores, from 0 to 100. A county is scored when it has data for
every factor with weight above 0, so a factor answered "Not at all" never leaves a county out.

## Extras

Custom sky-blue theme with self-hosted fonts (Bebas Neue, IBM Plex Mono, Inter), an animated
flight across the check-in page, a split-flap departures board, a route map, boarding passes,
and airport sound effects (takeoff, pass-by, touchdown chime, board flaps) with an on/off
switch. Every sound is synthesized in [sounds.py](sounds.py), so the repository holds no audio files.

## Files

| Path | What it is |
|---|---|
| `app.py` | The website |
| `scoring.py` | Factors, weights, and the fit score |
| `sounds.py` | Sound effects, made in code |
| `scripts/build_county_table.py` | Builds `data_clean/county_table.csv` from the raw downloads (population, USDA, Zillow, FEMA, metro areas) |
| `scripts/build_site_data.py` | Joins NOAA temperatures, County Business Patterns, and age shares by county code; writes `data_clean/site_counties.csv` |
| `data_clean/` | The files the website reads, plus `sources_manifest.csv` (URL, download time, size, SHA-256 of each raw file) |
| `output/` | Build logs and the cleaning log |

## Run it locally

```bash
uv sync
.venv/bin/streamlit run app.py
```

To rebuild the data, download the raw files listed in `data_clean/sources_manifest.csv` into
`data_raw/` (not in this repository), then run the two scripts in `scripts/` in order.
