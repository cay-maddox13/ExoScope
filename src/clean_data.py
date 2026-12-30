import pandas as pd
from pathlib import Path

# Define the location of our raw dataset
PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUT_PATH = PROJECT_ROOT / "data" / "raw" / "exoplanets.csv"
OUTPUT_PATH = PROJECT_ROOT / "data" / "processed" / "exoplanets_clean.csv"

# Load the raw CSV into a Pandas DataFrame
df = pd.read_csv(INPUT_PATH)

# Display the dataset dimensions
print("Dataset successfully loaded.")
print(f"Dataset dimensions: {df.shape}")

# Preview the first five records
# print("\nFirst 5 records:")
# print(df.head())

# Identify missing values in each column
missing_values = df.isna().sum()

# print("\nMissing values per column:")
# print(missing_values)

# Calculate the percentage of missing values
missing_percentage = (missing_values / len(df)) * 100

# print("\nMissing value percentages:")
# print(missing_percentage.round(2))

# Check for completely identical records
duplicate_rows = df.duplicated().sum()

# Check for repeated planet names
duplicate_planets = df.duplicated(subset=["pl_name"]).sum()


# Map NASA column names to descriptive names
column_names = {
    "pl_name": "planet_name",
    "hostname": "host_star",
    "disc_year": "discovery_year",
    "discoverymethod": "discovery_method",
    "pl_rade": "planet_radius_earth",
    "pl_bmasse": "planet_mass_earth",
    "pl_orbper": "orbital_period_days",
    "pl_eqt": "equilibrium_temp_k",
    "pl_orbsmax": "semi_major_axis_au",
    "sy_dist": "distance_pc",
    "st_teff": "stellar_temp_k",
    "st_rad": "stellar_radius_solar",
    "st_mass": "stellar_mass_solar"
}

# Rename DataFrame columns
df = df.rename(columns=column_names)


# Inspect column names, data types, and non-null values
# print("\nDataset information:")
# df.info()


# Scientific measurements expected to be positive
measurement_columns = [
    "planet_radius_earth",
    "planet_mass_earth",
    "orbital_period_days",
    "equilibrium_temp_k",
    "semi_major_axis_au",
    "distance_pc",
    "stellar_temp_k",
    "stellar_radius_solar",
    "stellar_mass_solar"
]

# Check for non-positive measurements
# print("\nInvalid measurement counts:")

 # for column in measurement_columns:
    # invalid_count = (df[column] <= 0).sum()
    # print(f"{column}: {invalid_count}")


# Ensure the processed data directory exists
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

# Save the cleaned dataset
df.to_csv(OUTPUT_PATH, index=False)

# Display a processing summary
print("\nData cleaning completed successfully.")
print(f"Total planets retained: {len(df)}")
print(f"Dataset dimensions: {df.shape}")
print(f"Cleaned dataset saved to: {OUTPUT_PATH}")




