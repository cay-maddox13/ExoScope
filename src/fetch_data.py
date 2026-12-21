import requests
import pandas as pd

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

response = requests.get(API_URL, params=params, timeout=30)
response.raise_for_status()

data = response.json()

df = pd.DataFrame(data)

df.to_csv("data/raw/exoplanets.csv", index=False)

print(f"Total planets retrieved: {len(df)}")
print(f"Dataset dimensions: {df.shape}")
print("Dataset successfully saved to data/raw/exoplanets.csv")