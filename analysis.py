"""
analysis.py - Beginner-friendly Pandas & NumPy analysis functions.
Adds simple derived columns and calculates summary statistics.
"""

import numpy as np
import pandas as pd
import config


def clean_and_enrich(raw_df):
    """
    Clean text/numeric columns with Pandas and add calculated columns using NumPy.
    """
    df = raw_df.copy()

    # Ensure numeric columns have numeric dtype (invalid values become NaN)
    numeric_cols = ["molecular_weight", "melting_point_c", "boiling_point_c", "ph_approx"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Trim extra spaces in text columns
    text_cols = ["name", "formula", "category", "water_solubility", "hazard_level", "common_use"]
    for col in text_cols:
        df[col] = df[col].fillna("").astype(str).str.strip()

    # 1. Physical state at ROOM_TEMP_C (default 25 C) using NumPy np.select
    # Note: Check melting point first so decomposing solids without BP are still marked Solid.
    temp = config.ROOM_TEMP_C
    state_conditions = [
        df["melting_point_c"] > temp,
        df["boiling_point_c"] < temp,
        (df["melting_point_c"] <= temp) & (df["boiling_point_c"].notna()),
    ]
    state_labels = ["Solid", "Gas", "Liquid"]
    df["state_at_room_temp"] = np.select(state_conditions, state_labels, default="Unknown")

    # 2. pH classification using config thresholds
    ph_conditions = [
        df["ph_approx"].isna(),
        df["ph_approx"] < config.ACIDIC_PH_MAX,
        df["ph_approx"] > config.BASIC_PH_MIN,
    ]
    ph_labels = ["N/A", "Acidic", "Basic"]
    df["ph_nature"] = np.select(ph_conditions, ph_labels, default="Neutral")

    # 3. Simple weight class using NumPy np.where
    df["weight_class"] = np.where(
        df["molecular_weight"] >= config.HIGH_MW_THRESHOLD,
        "Heavy",
        "Light",
    )

    # 4. Liquid temperature range (boiling point minus melting point)
    df["liquid_range_c"] = (df["boiling_point_c"] - df["melting_point_c"]).round(1)

    return df


def compute_statistics(df):
    """
    Calculate summary numbers using NumPy and Pandas for the console & HTML report.
    """
    mw_values = df["molecular_weight"].dropna().to_numpy()
    ph_values = df["ph_approx"].dropna().to_numpy()
    top_n = config.TOP_N

    stats = {
        "total_compounds": int(len(df)),
        "missing_boiling_points": int(df["boiling_point_c"].isna().sum()),
        "missing_ph_values": int(df["ph_approx"].isna().sum()),
        # Molecular weight stats (NumPy)
        "mw_mean": round(float(np.mean(mw_values)), 2) if len(mw_values) else 0.0,
        "mw_median": round(float(np.median(mw_values)), 2) if len(mw_values) else 0.0,
        "mw_std": round(float(np.std(mw_values)), 2) if len(mw_values) else 0.0,
        "mw_min": round(float(np.min(mw_values)), 2) if len(mw_values) else 0.0,
        "mw_max": round(float(np.max(mw_values)), 2) if len(mw_values) else 0.0,
        "mw_p75": round(float(np.percentile(mw_values, 75)), 2) if len(mw_values) else 0.0,
        # pH stats (NumPy)
        "ph_mean": round(float(np.mean(ph_values)), 2) if len(ph_values) else 0.0,
        "ph_min": round(float(np.min(ph_values)), 2) if len(ph_values) else 0.0,
        "ph_max": round(float(np.max(ph_values)), 2) if len(ph_values) else 0.0,
        # Quick counts
        "heavy_count": int((df["weight_class"] == "Heavy").sum()),
        "high_hazard_count": int((df["hazard_level"] == "High").sum()),
        "acidic_count": int((df["ph_nature"] == "Acidic").sum()),
        "basic_count": int((df["ph_nature"] == "Basic").sum()),
        # Grouped dictionaries (Pandas value_counts)
        "state_counts": df["state_at_room_temp"].value_counts().to_dict(),
        "ph_counts": df["ph_nature"].value_counts().to_dict(),
        "solubility_counts": df["water_solubility"].value_counts().to_dict(),
        # Top-N DataFrames
        "heaviest": df.nlargest(top_n, "molecular_weight")[
            ["name", "formula", "category", "molecular_weight", "state_at_room_temp"]
        ],
        "lightest": df.nsmallest(top_n, "molecular_weight")[
            ["name", "formula", "category", "molecular_weight", "state_at_room_temp"]
        ],
        "strongest_acids": df[df["ph_approx"] < config.ACIDIC_PH_MAX]
        .nsmallest(top_n, "ph_approx")[["name", "formula", "ph_approx", "hazard_level"]],
        "strongest_bases": df[df["ph_approx"] > config.BASIC_PH_MIN]
        .nlargest(top_n, "ph_approx")[["name", "formula", "ph_approx", "hazard_level"]],
    }

    return stats
