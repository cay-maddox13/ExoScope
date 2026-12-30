import requests
import pandas as pd
from pathlib import Path
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import sys

API_URL = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"

query = """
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

params = {
    "query": query,
    "format": "json"
}

retry_strategy = Retry(
    total=3,
    backoff_factor=1,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"]
)

session = requests.Session()

adapter = HTTPAdapter(max_retries=retry_strategy)

session.mount("https://", adapter)

try:
    response = session.get(API_URL, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

except requests.exceptions.RequestException as error:
    print(f"Error retrieving NASA exoplanet data: {error}")
    sys.exit(1)

if not data:
    print("Error: NASA returned an empty dataset.")
    sys.exit(1)

df = pd.DataFrame(data)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_PATH = PROJECT_ROOT / "data" / "raw" / "exoplanets.csv"

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(OUTPUT_PATH, index=False)

print(f"Total planets retrieved: {len(df)}")
print(f"Dataset dimensions: {df.shape}")
print("Dataset successfully saved to data/raw/exoplanets.csv")