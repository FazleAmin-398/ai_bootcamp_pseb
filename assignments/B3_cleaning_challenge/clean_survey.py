"""Assignment B3: clean a messy student survey (data/survey_dirty.csv).

Write each function, then `clean_survey` that chains them, and `validate_survey` that checks the
result. Record every decision in DECISIONS.md (graded by hand).

    uv run pytest -v
"""

import pandas as pd

CITY_ALIASES = {  # keep
    "lhr": "Lahore", "lahore": "Lahore", "khi": "Karachi", "karachi": "Karachi",
    "isb": "Islamabad", "islamabad": "Islamabad", "pindi": "Rawalpindi", "rawalpindi": "Rawalpindi",
    "faisalabad": "Faisalabad", "multan": "Multan", "peshawar": "Peshawar", "quetta": "Quetta",
}
TIMESTAMP_FORMATS = ["%Y-%m-%d %H:%M", "%d/%m/%Y %I:%M %p"]  # keep
MIN_AGE, MAX_AGE = 16, 60  # keep
COLUMNS = ["respondent_id", "timestamp", "email", "age", "city", "monthly_spend", "satisfaction",
           "would_recommend"]  # keep


def parse_timestamp(raw: pd.Series) -> pd.Series:
    """Parse both TIMESTAMP_FORMATS (the second is day-first with AM/PM). Anything else -> NaT."""
    parsed = pd.to_datetime(raw, format=TIMESTAMP_FORMATS[0], errors="coerce")
    alternate = pd.to_datetime(raw, format=TIMESTAMP_FORMATS[1], errors="coerce")
    return parsed.fillna(alternate)


def clean_email(raw: pd.Series) -> pd.Series:
    """Strip spaces and lower-case."""
    # TODO: write your code here
    return raw.str.strip().str.lower()
    raise NotImplementedError


def clean_age(raw: pd.Series) -> pd.Series:
    """Take the number at the START of the text ("19 years" -> 19, "21.0" -> 21; "twenty" -> missing),
    then set ages outside MIN_AGE..MAX_AGE to missing. Return dtype "Int64".

    Hint: raw.astype("string").str.extract(r"^\\s*(\\d+(?:\\.\\d+)?)")[0], then pd.to_numeric.
    """
    # TODO: write your code here
    age = raw.astype("string").str.extract(r"^\\s*(\\d+(?:\\.\\d+)?)")[0]
    age = pd.to_numeric(age, errors="coerce")
    age = age[(age >= MIN_AGE) & (age <= MAX_AGE)]
    return age.astype("Int64")  
    raise NotImplementedError


def clean_city(raw: pd.Series) -> pd.Series:
    """Strip, lower-case and map through CITY_ALIASES; unknown -> missing."""
    # TODO: write your code here
    cleaned_city = raw.str.strip().str.lower().map(CITY_ALIASES)
    return cleaned_city
    raise NotImplementedError


def parse_spend(raw: pd.Series) -> pd.Series:
    """Monthly spend in rupees as a float: "Rs 5,000" -> 5000, "28750" -> 28750, "3.5k" -> 3500.

    Remove "Rs", spaces and commas; a trailing "k" means thousands. Anything else -> missing.
    """
    # TODO: write your code here
    spend = raw.astype("string").str.replace(r"[^\d\.k]", "", regex=True)
    spend = spend.str.replace(r"k$", "000", regex=True)
    spend = pd.to_numeric(spend, errors="coerce")
    return spend    
    raise NotImplementedError


def clean_satisfaction(raw: pd.Series) -> pd.Series:
    """A whole number from 1 to 5: accept "4", "4 stars", "1 star". Anything else ("3.5", "7", "good",
    "") -> missing. Return dtype "Int64".

    Hint: raw.astype("string").str.extract(r"^\\s*([1-5])(?:\\s*stars?)?\\s*$")[0]
    """
    # TODO: write your code here
    satisfaction = raw.astype("string").str.extract(r"^\\s*([1-5])(?:\\s*stars?)?\\s*$")[0]
    satisfaction = pd.to_numeric(satisfaction, errors="coerce")
    return satisfaction.astype("Int64")
    raise NotImplementedError


def clean_recommend(raw: pd.Series) -> pd.Series:
    """"Yes"/"yes"/"Y" -> "Yes", "No"/"no"/"N" -> "No", anything else -> missing."""
    # TODO: write your code here
    recommend = raw.astype("string").str.strip().str.lower()
    recommend = recommend.map({"yes": "Yes", "y": "Yes", "no": "No", "n": "No"})
    return recommend    
    raise NotImplementedError


def deduplicate(df: pd.DataFrame) -> pd.DataFrame:
    """Drop exact duplicate rows, then keep only the LATEST response (by timestamp) for each email.

    Run this on data whose timestamp and email columns are already cleaned.
    """
    # TODO: write your code here
    df = df.drop_duplicates()
    df = df.sort_values(by="timestamp", ascending=False).drop_duplicates(subset="email", keep="first")
    return df   
    raise NotImplementedError


def clean_survey(raw: pd.DataFrame) -> pd.DataFrame:
    """Apply every cleaner to its column, then deduplicate. Return the COLUMNS in order, sorted by
    respondent_id, with a fresh 0..n-1 index."""
    # TODO: write your code here
    cleaned_df = pd.DataFrame()
    cleaned_df["respondent_id"] = raw["respondent_id"]
    cleaned_df["timestamp"] = parse_timestamp(raw["timestamp"])
    cleaned_df["email"] = clean_email(raw["email"])
    cleaned_df["age"] = clean_age(raw["age"])
    cleaned_df["city"] = clean_city(raw["city"])
    cleaned_df["monthly_spend"] = parse_spend(raw["monthly_spend"])
    cleaned_df["satisfaction"] = clean_satisfaction(raw["satisfaction"])
    cleaned_df["would_recommend"] = clean_recommend(raw["would_recommend"])
    cleaned_df = deduplicate(cleaned_df)
    cleaned_df = cleaned_df[COLUMNS].sort_values(by="respondent_id").reset_index(drop=True)
    return cleaned_df
    raise NotImplementedError


def validate_survey(df: pd.DataFrame) -> list[str]:
    """Return a list of problems ([] if clean). Check, in this order:

    - "missing columns" if any of COLUMNS is absent (and return straight away)
    - "duplicate emails" if any email appears more than once
    - "bad timestamps" if any timestamp is missing
    - "age out of range" if any non-missing age is outside MIN_AGE..MAX_AGE
    - "bad satisfaction" if any non-missing satisfaction is outside 1..5
    - "unknown city" if any non-missing city is not one of CITY_ALIASES' values
    """
    # TODO: write your code here
    problems = []
    if not all(col in df.columns for col in COLUMNS):
        problems.append("missing columns")
        return problems
    if df["email"].duplicated().any():
        problems.append("duplicate emails")
    if df["timestamp"].isnull().any():
        problems.append("bad timestamps")
    if df["age"].notnull() & ((df["age"] < MIN_AGE) | (df["age"] > MAX_AGE)).any():
        problems.append("age out of range")
    if df["satisfaction"].notnull() & ((df["satisfaction"] < 1) | (df["satisfaction"] > 5)).any():
        problems.append("bad satisfaction")
    if df["city"].notnull() & (~df["city"].isin(CITY_ALIASES)).any():
        problems.append("unknown city")
    return problems
