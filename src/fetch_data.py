import requests
import pandas as pd
from pathlib import Path
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import sys


# ==============================
# Configuration
# ==============================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_PATH = PROJECT_ROOT / "data" / "raw" / "exoplanets.csv"

API_URL = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"

QUERY = """
SELECT
    pl_name,
    hostname,
    disc_year,
    discoverymethod,
    pl_rade,
    pl_bmasse,
    pl_orbper,
    pl_eqt,
    pl_orbsmax,
    sy_dist,
    st_teff,
    st_rad,
    st_mass
FROM pscomppars
"""

PARAMS = {
    "query": QUERY,
    "format": "json"
}


# ==============================
# Data retrieval functions
# ==============================

def create_session():
    """Create an HTTP session with automatic retry behavior."""

    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"]
    )

    session = requests.Session()

    adapter = HTTPAdapter(max_retries=retry_strategy)

    session.mount("https://", adapter)

    return session


def fetch_data():
    """Retrieve exoplanet data from the NASA Exoplanet Archive."""

    with create_session() as session:
        response = session.get(
            API_URL,
            params=PARAMS,
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

    if not data:
        raise ValueError("NASA returned an empty dataset.")

    return pd.DataFrame(data)


def save_data(df):
    """Save the raw exoplanet dataset to a CSV file."""

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(OUTPUT_PATH, index=False)


# ==============================
# Main execution
# ==============================

def main():
    print("ExoScope Data Retrieval")
    print("-" * 30)

    try:
        df = fetch_data()

        save_data(df)

    except (requests.exceptions.RequestException, ValueError, OSError) as error:
        print(f"Error retrieving or saving exoplanet data: {error}")
        sys.exit(1)

    print("\nData retrieval completed successfully.")
    print(f"Total planets retrieved: {len(df)}")
    print(f"Dataset dimensions: {df.shape}")
    print(f"Raw dataset saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
