"""
main.py - Entry point for ChemData Analyzer.

Usage:
  python main.py           -> Open the interactive menu
  python main.py --report  -> Rebuild DB, print summary, and generate report/index.html
"""

import sys
import config
import database as db
import analysis
import report_generator


def load_and_analyze():
    """Fetch rows from SQLite, enrich with Pandas/NumPy, and compute summaries."""
    raw_df = db.get_all_compounds(config.DB_PATH)
    df = analysis.clean_and_enrich(raw_df)
    stats = analysis.compute_statistics(df)
    category_summary = db.run_category_summary_sql(config.DB_PATH)
    hazard_summary = db.run_hazard_summary_sql(config.DB_PATH)
    return df, stats, category_summary, hazard_summary


def show_summary():
    """Print SQL, Pandas, and NumPy summary stats in the terminal."""
    df, stats, category_summary, hazard_summary = load_and_analyze()
    print("\n--- Overall Summary (NumPy & Pandas) ---")
    print(f"Total compounds      : {stats['total_compounds']}")
    print(f"Avg molecular weight : {stats['mw_mean']} g/mol (Median: {stats['mw_median']}, Std: {stats['mw_std']})")
    print(f"MW range             : {stats['mw_min']} to {stats['mw_max']} g/mol")
    print(f"Physical states @{config.ROOM_TEMP_C:.0f}C : {stats['state_counts']}")
    print(f"pH nature counts     : {stats['ph_counts']}")
    print(f"Missing BP / pH      : {stats['missing_boiling_points']} / {stats['missing_ph_values']}")

    print("\n--- Category Summary (SQL GROUP BY) ---")
    print(category_summary.to_string(index=False))

    print("\n--- Hazard Summary (SQL GROUP BY) ---")
    print(hazard_summary.to_string(index=False))


def ask_optional_float(prompt):
    """Read a float from user input, or return None if left blank."""
    raw = input(prompt).strip()
    if not raw:
        return None
    try:
        return float(raw)
    except ValueError:
        print("Invalid number entered; saving as blank.")
        return None


def add_new_compound():
    """Interactive prompt to add a compound into SQLite + CSV."""
    print("\n--- Add a New Compound ---")
    name = input("Name (e.g., Magnesium Hydroxide): ").strip()
    formula = input("Formula (e.g., Mg(OH)2): ").strip()
    category = input("Category (Acid/Base/Salt/Organic/Inorganic): ").strip() or "Inorganic"

    if not name or not formula:
        print("Name and formula are required.")
        return

    mw_raw = input("Molecular weight in g/mol (e.g., 58.32): ").strip()
    try:
        molecular_weight = float(mw_raw)
    except ValueError:
        print("Molecular weight must be a valid number.")
        return

    melting_point = ask_optional_float("Melting point in C (optional, Enter to skip): ")
    boiling_point = ask_optional_float("Boiling point in C (optional, Enter to skip): ")
    ph_approx = ask_optional_float("Approximate aqueous pH 0-14 (optional, Enter to skip): ")
    solubility = input("Water solubility (High/Moderate/Low/Insoluble) [Moderate]: ").strip() or "Moderate"
    hazard = input("Hazard level (Low/Medium/High) [Low]: ").strip() or "Low"
    common_use = input("Common use (short description): ").strip()

    new_id = db.add_compound(
        config.DB_PATH,
        config.CSV_PATH,
        {
            "name": name,
            "formula": formula,
            "category": category,
            "molecular_weight": molecular_weight,
            "melting_point_c": melting_point,
            "boiling_point_c": boiling_point,
            "ph_approx": ph_approx,
            "water_solubility": solubility,
            "hazard_level": hazard,
            "common_use": common_use,
        },
    )
    print(f"Added '{name}' ({formula}) with ID {new_id} to SQLite and CSV!")


def search_menu():
    """Search compounds using parameterized SQL LIKE."""
    keyword = input("\nEnter search keyword (name, formula, or use): ").strip()
    if not keyword:
        print("Please enter a keyword.")
        return
    results = db.search_compounds(config.DB_PATH, keyword)
    if results.empty:
        print("No matching compounds found.")
    else:
        print(f"\nFound {len(results)} result(s):")
        print(results.to_string(index=False))


def filter_menu():
    """Filter compounds by category and/or hazard level."""
    category = input("\nCategory (Acid/Base/Salt/Organic/Inorganic, Enter for all): ").strip() or None
    hazard = input("Hazard level (High/Medium/Low, Enter for all): ").strip() or None
    results = db.filter_compounds_sql(config.DB_PATH, category=category, hazard_level=hazard)
    if results.empty:
        print("No compounds matched those filters.")
    else:
        print(f"\nFound {len(results)} compound(s):")
        print(results.to_string(index=False))


def delete_menu():
    """Delete a compound by ID."""
    raw_id = input("\nEnter the compound ID to delete: ").strip()
    if not raw_id.isdigit():
        print("ID must be a positive number.")
        return
    deleted = db.delete_compound(config.DB_PATH, config.CSV_PATH, int(raw_id))
    if deleted:
        print(f"Deleted compound ID {raw_id} from SQLite and CSV.")
    else:
        print(f"No compound found with ID {raw_id}.")


def build_report():
    """Generate the HTML/CSS dashboard report."""
    df, stats, category_summary, hazard_summary = load_and_analyze()
    output_path = report_generator.generate_html_report(df, stats, category_summary, hazard_summary)
    print(f"\nHTML report generated at: {output_path}")
    print("Open that file in any web browser to view the dashboard!")


def main():
    count = db.init_database(config.CSV_PATH, config.DB_PATH)
    print(f"Loaded {count} compounds from {config.CSV_PATH} into {config.DB_PATH}.")

    if "--report" in sys.argv:
        show_summary()
        build_report()
        return

    while True:
        print("\n====================================")
        print(f"  {config.REPORT_TITLE} (Menu)")
        print("====================================")
        print("1. View Summary Stats (SQL + Pandas + NumPy)")
        print("2. Add a New Compound")
        print("3. Search Compound")
        print("4. Filter Compounds (Category / Hazard)")
        print("5. Delete a Compound by ID")
        print("6. Generate HTML Dashboard Report")
        print("7. Exit")

        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            show_summary()
        elif choice == "2":
            add_new_compound()
        elif choice == "3":
            search_menu()
        elif choice == "4":
            filter_menu()
        elif choice == "5":
            delete_menu()
        elif choice == "6":
            build_report()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
