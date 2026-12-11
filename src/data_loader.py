
import os
import pandas as pd
from dotenv import load_dotenv
from fredapi import Fred
from pathlib import Path


# Standard US Treasury maturities and FRED series IDs
TREASURY_SERIES = {
    "1M": "DGS1MO",
    "3M": "DGS3MO",
    "6M": "DGS6MO",
    "1Y": "DGS1",
    "2Y": "DGS2",
    "3Y": "DGS3",
    "5Y": "DGS5",
    "7Y": "DGS7",
    "10Y": "DGS10",
    "20Y": "DGS20",
    "30Y": "DGS30",
}


def load_treasury_yields(start_date, end_date, project_root):
    """
    Download daily US Treasury yields from FRED.

    Parameters
    ----------
    start_date : str
        Start date in YYYY-MM-DD format.
    end_date : str
        End date in YYYY-MM-DD format.
    project_root : Path
        Main project directory.

    Returns
    -------
    pd.DataFrame
        Treasury yields indexed by date.
    """

    project_root = Path(project_root)

    load_dotenv(project_root / ".env")

    api_key = os.getenv("FRED_API_KEY")

    if not api_key:
        raise ValueError("FRED_API_KEY not found in .env")

    fred = Fred(api_key=api_key)

    data = {}

    for maturity, series_id in TREASURY_SERIES.items():

        print(f"Downloading {maturity}...")

        data[maturity] = fred.get_series(
            series_id,
            observation_start=start_date,
            observation_end=end_date
        )

    yields = pd.DataFrame(data)

    yields.index = pd.to_datetime(yields.index)
    yields.index.name = "Date"

    return yields.sort_index()

def clean_treasury_yields(df):
    """
    Clean and validate Treasury yield data.

    Parameters
    ----------
    df : pd.DataFrame
        Raw Treasury yield data.

    Returns
    -------
    pd.DataFrame
        Cleaned Treasury yield data.
    """

    # Preserve the original dataset
    cleaned = df.copy()

    # Convert dates to datetime format
    cleaned.index = pd.to_datetime(cleaned.index)

    # Sort dates from oldest to newest
    cleaned = cleaned.sort_index()

    # Remove duplicate dates
    cleaned = cleaned[
        ~cleaned.index.duplicated(keep="first")
    ]

    # Ensure all yield values are numeric
    cleaned = cleaned.apply(
        pd.to_numeric,
        errors="coerce"
    )

    # Remove dates where every maturity is missing
    cleaned = cleaned.dropna(how="all")

    # Validate the result
    assert cleaned.index.is_monotonic_increasing
    assert not cleaned.index.has_duplicates

    print("Data cleaning completed successfully!")

    return cleaned
