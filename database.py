"""
database.py - Simple SQLite + SQL helper functions.
Uses Python's built-in sqlite3 module (no extra database server needed).
"""

import sqlite3
import pandas as pd


CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS compounds (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    formula TEXT NOT NULL,
    category TEXT NOT NULL,
    molecular_weight REAL NOT NULL,
    melting_point_c REAL,
    boiling_point_c REAL,
    ph_approx REAL,
    water_solubility TEXT NOT NULL,
    hazard_level TEXT NOT NULL,
    common_use TEXT
);
"""


def get_connection(db_path):
    """Open a connection to the SQLite database."""
    return sqlite3.connect(db_path)


def init_database(csv_path, db_path):
    """Load data from the CSV file into a fresh SQLite table."""
    df = pd.read_csv(csv_path)
    with get_connection(db_path) as conn:
        conn.execute("DROP TABLE IF EXISTS compounds;")
        conn.execute(CREATE_TABLE_SQL)
        df.to_sql("compounds", conn, if_exists="append", index=False)
    return len(df)


def get_all_compounds(db_path):
    """Fetch all compounds from SQLite as a Pandas DataFrame."""
    with get_connection(db_path) as conn:
        return pd.read_sql_query("SELECT * FROM compounds ORDER BY id ASC;", conn)


def run_category_summary_sql(db_path):
    """SQL GROUP BY: count and molecular weight stats per category."""
    query = """
    SELECT
        category,
        COUNT(*) AS compound_count,
        ROUND(AVG(molecular_weight), 2) AS avg_mw,
        ROUND(MIN(molecular_weight), 2) AS min_mw,
        ROUND(MAX(molecular_weight), 2) AS max_mw
    FROM compounds
    GROUP BY category
    ORDER BY compound_count DESC;
    """
    with get_connection(db_path) as conn:
        return pd.read_sql_query(query, conn)


def run_hazard_summary_sql(db_path):
    """SQL GROUP BY: count compounds by hazard level."""
    query = """
    SELECT
        hazard_level,
        COUNT(*) AS total
    FROM compounds
    GROUP BY hazard_level
    ORDER BY
        CASE hazard_level
            WHEN 'High' THEN 1
            WHEN 'Medium' THEN 2
            WHEN 'Low' THEN 3
            ELSE 4
        END;
    """
    with get_connection(db_path) as conn:
        return pd.read_sql_query(query, conn)


def search_compounds(db_path, keyword):
    """Parameterized SQL search across name, formula, and common use."""
    pattern = f"%{keyword.strip()}%"
    query = """
    SELECT id, name, formula, category, molecular_weight, ph_approx, hazard_level, common_use
    FROM compounds
    WHERE name LIKE ? OR formula LIKE ? OR common_use LIKE ?
    ORDER BY name ASC;
    """
    with get_connection(db_path) as conn:
        return pd.read_sql_query(query, conn, params=(pattern, pattern, pattern))


def filter_compounds_sql(db_path, category=None, hazard_level=None):
    """Filter compounds dynamically using safe parameterized SQL."""
    clauses = []
    params = []

    if category:
        clauses.append("LOWER(category) = LOWER(?)")
        params.append(category.strip())
    if hazard_level:
        clauses.append("LOWER(hazard_level) = LOWER(?)")
        params.append(hazard_level.strip())

    where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    query = f"""
    SELECT id, name, formula, category, molecular_weight, melting_point_c,
           boiling_point_c, ph_approx, water_solubility, hazard_level
    FROM compounds
    {where_sql}
    ORDER BY molecular_weight DESC;
    """
    with get_connection(db_path) as conn:
        return pd.read_sql_query(query, conn, params=params)


def add_compound(db_path, csv_path, compound):
    """Insert a new compound into SQLite and save it back to the CSV file."""
    with get_connection(db_path) as conn:
        cur = conn.execute("SELECT COALESCE(MAX(id), 0) + 1 FROM compounds;")
        new_id = cur.fetchone()[0]

        conn.execute(
            """
            INSERT INTO compounds (
                id, name, formula, category, molecular_weight,
                melting_point_c, boiling_point_c, ph_approx,
                water_solubility, hazard_level, common_use
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
            """,
            (
                new_id,
                compound["name"],
                compound["formula"],
                compound["category"],
                compound["molecular_weight"],
                compound["melting_point_c"],
                compound["boiling_point_c"],
                compound["ph_approx"],
                compound["water_solubility"],
                compound["hazard_level"],
                compound["common_use"],
            ),
        )
        conn.commit()

    # Keep the CSV synced so data is never lost when rebuilding the DB
    updated_df = get_all_compounds(db_path)
    updated_df.to_csv(csv_path, index=False)
    return new_id


def delete_compound(db_path, csv_path, compound_id):
    """Delete a compound by ID and keep the CSV file synced."""
    with get_connection(db_path) as conn:
        cur = conn.execute("DELETE FROM compounds WHERE id = ?;", (compound_id,))
        deleted = cur.rowcount > 0
        conn.commit()

    if deleted:
        updated_df = get_all_compounds(db_path)
        updated_df.to_csv(csv_path, index=False)
    return deleted
