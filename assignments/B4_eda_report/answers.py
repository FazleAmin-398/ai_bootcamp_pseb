"""Assignment B4, Part A: the numbers behind your EDA report.

data/air_quality.csv: daily PM2.5 (µg/m³) and temperature (°C) for four cities, 2024-2025.
Some pm25 values are missing (sensor gaps): ignore them, don't count them as zero.

    uv run pytest -v
"""

import pandas as pd


def load_air(path: str = "data/air_quality.csv") -> pd.DataFrame:  # keep
    """Given to you: the data with a real datetime `date` column."""
    return pd.read_csv(path, parse_dates=["date"])


def city_averages(air: pd.DataFrame, year: int) -> pd.Series:
    """Average PM2.5 per city in the given year, rounded to 1, highest first."""
    # TODO: write your code here
    air_filtered = air[air["date"].dt.year == year]
    averages = air_filtered.groupby("city")["pm25"].mean().round(1).sort_values(ascending=False)
    return averages
    raise NotImplementedError


def worst_calendar_month(air: pd.DataFrame) -> str:
    """The calendar month name ("January"...) with the highest average PM2.5 across all cities and
    both years. Hint: group by air["date"].dt.month_name()."""
    # TODO: write your code here
    air["month"] = air["date"].dt.month_name()
    month_avg = air.groupby("month")["pm25"].mean()
    worst_month = month_avg.idxmax()
    return worst_month  
    raise NotImplementedError


def days_above(air: pd.DataFrame, threshold: float = 100.0) -> pd.Series:
    """For each city, the % of days WITH a reading whose PM2.5 is above threshold, rounded to 1,
    highest first."""
    # TODO: write your code here
    days_above_threshold = air.groupby("city").apply(lambda x: (x["pm25"] > threshold).sum() / len(x) * 100)
    days_above_threshold = days_above_threshold.round(1).sort_values(ascending=False)
    return days_above_threshold 
    raise NotImplementedError


def temperature_correlation(air: pd.DataFrame) -> pd.Series:
    """For each city, the Pearson correlation between temperature_c and pm25, rounded to 2,
    in city name order."""
    # TODO: write your code here
    correlations = air.groupby("city").apply(lambda x: x["temperature_c"].corr(x["pm25"]).round(2))
    return correlations 
    raise NotImplementedError


def year_over_year_change(air: pd.DataFrame, city: str, month: int) -> float:
    """% change in a city's average PM2.5 for one calendar month, from 2024 to 2025, rounded to 1.

    (avg_2025 - avg_2024) / avg_2024 * 100
    """
    # TODO: write your code here
    avg_2024 = air[(air["city"] == city) & (air["date"].dt.year == 2024) & (air["date"].dt.month == month)]["pm25"].mean()
    avg_2025 = air[(air["city"] == city) & (air["date"].dt.year == 2025) & (air["date"].dt.month == month)]["pm25"].mean()
    change = ((avg_2025 - avg_2024) / avg_2024 * 100).round(1)
    return change   
    raise NotImplementedError
