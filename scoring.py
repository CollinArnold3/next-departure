"""Factors, weights, and the fit score. The methodology page describes
exactly what this file does, so change both together."""

from dataclasses import dataclass

import numpy as np
import pandas as pd

MONTHS = [f"t{m:02d}" for m in range(1, 13)]
# The data columns each factor needs. Distance is known for every county, and a county
# with no disaster declaration has 0, so those two factors never leave a county out.
NEEDS = {
    "distance": [], "rent": ["rent"], "income": ["income"], "unemployment": ["unemployment"],
    "finance_per_1000": ["finance_per_1000"], "young_share": ["young_share"],
    "mig_per_1000": ["mig_per_1000"], "temp_gap": MONTHS, "disasters": [],
}


@dataclass(frozen=True)
class Factor:
    key: str           # column in the scored table
    name: str          # plain label
    unit: str          # unit of the raw value
    better: str        # "lower" or "higher"
    question: str      # what the check-in asks
    source: str
    date: str
    measures: str


FACTORS = [
    Factor("distance", "Close to home", "miles", "lower",
           "How much does being close to family matter?",
           "U.S. Census Bureau, county gazetteer (county centers)", "2025",
           "Straight-line distance from the center of your home county"),
    Factor("rent", "Low rent", "$ per month", "lower",
           "How much does a low rent matter?",
           "Zillow Observed Rent Index (ZORI), all homes, smoothed", "October 2026",
           "Typical monthly asking rent"),
    Factor("income", "High local income", "$ per year", "higher",
           "How much do higher local paychecks matter?",
           "USDA Economic Research Service (from Census SAIPE)", "2022",
           "Median household income"),
    Factor("unemployment", "Strong job market", "% unemployed", "lower",
           "How much does a strong job market matter?",
           "USDA Economic Research Service (from BLS LAUS)", "2023",
           "Unemployment rate"),
    Factor("finance_per_1000", "Finance job scene", "finance jobs per 1,000 residents", "higher",
           "How much does a big local finance and insurance industry matter?",
           "U.S. Census Bureau, County Business Patterns (NAICS 52, finance and insurance)", "2023",
           "Jobs at finance and insurance businesses located in the county, per 1,000 residents"),
    Factor("young_share", "Young professionals", "% of residents aged 25 to 34", "higher",
           "How much do you want lots of people your age around?",
           "U.S. Census Bureau, county population by age and sex (Vintage 2024)", "July 1, 2024",
           "Share of residents aged 25 to 34"),
    Factor("mig_per_1000", "Where people are moving", "net movers per 1,000 residents", "higher",
           "How much do you want to land where people are moving to?",
           "U.S. Census Bureau, population estimates (Vintage 2024)", "2024",
           "Net domestic migration per 1,000 residents"),
    Factor("temp_gap", "Your kind of weather", "°F from your ideal", "lower",
           "How much does the weather matter?",
           "NOAA NCEI nClimDiv county temperatures", "2015 to 2024 monthly means",
           "Average gap between each month's mean temperature and your ideal"),
    Factor("disasters", "Few disasters", "federal disasters since 2015", "lower",
           "How much does avoiding natural disasters matter?",
           "FEMA OpenFEMA Disaster Declarations Summaries (COVID-19 excluded)",
           "January 2015 to December 2026",
           "Distinct federally declared disasters naming the county"),
]
FACTOR_BY_KEY = {f.key: f for f in FACTORS}

IMPORTANCE = {"Not at all": 0, "A little": 1, "Somewhat": 2, "A lot": 3, "Must-have": 4}


def weights_from_answers(points: dict) -> dict:
    """Points 0-4 per factor -> weights that add to 1. All zero -> equal weights."""
    total = sum(points.values())
    if total == 0:
        return {k: 1 / len(points) for k in points}
    return {k: v / total for k, v in points.items()}


def miles_from(lat0, lon0, lat, lon):
    """Great-circle (straight-line) distance in miles."""
    r = 3958.8
    p0, p1 = np.radians(lat0), np.radians(lat)
    dphi = p1 - p0
    dlmb = np.radians(lon) - np.radians(lon0)
    a = np.sin(dphi / 2) ** 2 + np.cos(p0) * np.cos(p1) * np.sin(dlmb / 2) ** 2
    return 2 * r * np.arcsin(np.sqrt(a))


def percentile_score(values: pd.Series, better: str) -> pd.Series:
    """0-100 among the scored counties that have a value; the best gets 100, the worst 0.
    A county with no value gets no score (missing)."""
    x = values if better == "higher" else -values
    r = x.rank(method="average")
    n = x.notna().sum()
    return (r - 1) / (n - 1) * 100 if n > 1 else r * 0 + 100


def required_columns(weights: dict) -> list:
    """Columns a county must have to be scored: those of every factor with weight above 0."""
    return sorted({c for k, w in weights.items() if w > 0 for c in NEEDS[k]})


def score(counties: pd.DataFrame, home_fips: str, ideal_temp: float, weights: dict) -> pd.DataFrame:
    """Return the scored counties, best fit first."""
    df = counties.dropna(subset=required_columns(weights)).copy()
    home = counties.loc[counties.fips == home_fips].iloc[0]
    df["distance"] = miles_from(home.lat, home.lon, df.lat, df.lon)
    df["temp_gap"] = (df[MONTHS] - ideal_temp).abs().mean(axis=1, skipna=False)
    df["fit"] = 0.0
    for f in FACTORS:
        df[f"pct_{f.key}"] = percentile_score(df[f.key], f.better)
        # A factor with weight 0 adds 0 points, even for a county with no value for it.
        df[f"pts_{f.key}"] = (weights[f.key] * df[f"pct_{f.key}"]).fillna(0)
        df["fit"] += df[f"pts_{f.key}"]
    df = df.sort_values(["fit", "population"], ascending=[False, False]).reset_index(drop=True)
    df.insert(0, "rank", range(1, len(df) + 1))
    df["label"] = df["county"] + ", " + df["state"]
    return df
