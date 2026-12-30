import pandas as pd
from pathlib import Path

# ==============================
# Configuration
# ==============================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUT_PATH = PROJECT_ROOT / "data" / "raw" / "exoplanets.csv"
OUTPUT_PATH = PROJECT_ROOT / "data" / "processed" / "exoplanets_clean.csv"

# Map NASA column names to descriptive names
COLUMN_NAMES = {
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

# Scientific measurements expected to be positive
MEASUREMENT_COLUMNS = [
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


# ==============================
# Data processing functions
# ==============================

def load_data():
    """Load the raw exoplanet dataset."""
    return pd.read_csv(INPUT_PATH)


def rename_columns(df):
    """Replace NASA abbreviations with descriptive column names."""
    return df.rename(columns=COLUMN_NAMES, errors="raise")


def validate_data(df):
    """Check the dataset for duplicates and invalid measurements."""

    duplicate_rows = df.duplicated().sum()
    duplicate_planets = df.duplicated(
        subset=["planet_name"]
    ).sum()

    if duplicate_rows > 0:
        raise ValueError(
            f"Found {duplicate_rows} duplicate rows."
        )

    if duplicate_planets > 0:
        raise ValueError(
            f"Found {duplicate_planets} duplicate planet names."
        )

    for column in MEASUREMENT_COLUMNS:
        invalid_count = (df[column] <= 0).sum()

        if invalid_count > 0:
            raise ValueError(
                f"Found {invalid_count} invalid values in {column}."
            )

    print("Data validation passed.")


def save_data(df):
    """Save the cleaned dataset to a CSV file."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)


# ==============================
# Main execution
# ==============================

def main():
    print("ExoScope Data Cleaning")
    print("-" * 30)

    df = load_data()

    print(f"Records loaded: {len(df)}")

    df = rename_columns(df)

    validate_data(df)

    save_data(df)

    print("\nData cleaning completed successfully.")
    print(f"Total planets retained: {len(df)}")
    print(f"Dataset dimensions: {df.shape}")
    print(f"Cleaned dataset saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
