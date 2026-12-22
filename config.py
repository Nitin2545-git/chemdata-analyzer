"""
config.py - Change these simple settings to customize the whole project!
No need to touch the other files for basic updates.
"""

# File paths
CSV_PATH = "data/compounds.csv"
DB_PATH = "compounds.db"
SQL_FILE_PATH = "sql/queries.sql"
REPORT_DIR = "report"
REPORT_HTML_PATH = "report/index.html"
REPORT_CSS_PATH = "report/style.css"

# Report appearance (easy to change if HR asks!)
REPORT_TITLE = "ChemData Analyzer"
REPORT_SUBTITLE = "Chemical Compound Properties & Safety Summary (Python • SQL • Pandas • NumPy)"
AUTHOR_NAME = "Nitin Agarwal"
PRIMARY_COLOR = "#0f766e"      # Teal (try "#2563eb" for blue or "#7c3aed" for purple)
ACCENT_COLOR = "#0d9488"

# Analysis rules / thresholds (change any number and re-run main.py!)
ROOM_TEMP_C = 25.0             # Used to decide Solid / Liquid / Gas
ACIDIC_PH_MAX = 6.5            # pH below this -> Acidic
BASIC_PH_MIN = 7.5             # pH above this -> Basic (in between -> Neutral)
HIGH_MW_THRESHOLD = 100.0      # Molecular weight >= this -> "Heavy" compound
TOP_N = 5                      # How many items to show in Top-N lists
