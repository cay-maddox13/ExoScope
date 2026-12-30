import pandas as pd
from pathlib import Path


# ==============================
# Configuration
# ==============================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUT_PATH = PROJECT_ROOT / "data" / "processed" / "exoplanets_clean.csv"

ANALYSIS_COLUMNS = [
    "planet_radius_earth",
    "planet_mass_earth",
    "orbital_period_days",
    "equilibrium_temp_k",
    "distance_pc"
]

EXTREME_COLUMNS = [
    "planet_radius_earth",
    "planet_mass_earth",
    "orbital_period_days"
]


# ==============================
# Analysis functions
# ==============================

def load_data():
    """Load the cleaned exoplanet dataset."""
    return pd.read_csv(INPUT_PATH)


def descriptive_statistics(df):
    """Calculate descriptive statistics for planetary measurements."""
    return df[ANALYSIS_COLUMNS].describe().T


def extreme_measurements(df):
    """Identify planets with the maximum recorded measurements."""

    results = []

    for column in EXTREME_COLUMNS:

        # Skip columns containing only missing values
        if df[column].notna().any():

            max_index = df[column].idxmax()

            results.append({
                "measurement": column,
                "planet_name": df.loc[max_index, "planet_name"],
                "value": df.loc[max_index, column]
            })

    return pd.DataFrame(
        results,
        columns=["measurement", "planet_name", "value"]
    )


# ==============================
# Main execution
# ==============================

def main():
    print("ExoScope Statistical Analysis")
    print("-" * 30)

    df = load_data()

    print(f"Total planets: {len(df)}")

    statistics = descriptive_statistics(df)

    print("\nDescriptive statistics:")
    print(statistics.round(2).to_string())

    extremes = extreme_measurements(df)

    print("\nExtreme planetary measurements:")
    print(extremes.to_string(index=False))


if __name__ == "__main__":
    main()

