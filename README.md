# ChemData Analyzer

A simple, clean data analysis project combining **Chemistry domain knowledge** with **Python, SQL (SQLite), Pandas, NumPy, HTML, and CSS**.

It loads a dataset of 36 common chemical compounds into a local SQLite database, cleans and enriches the data using Pandas and NumPy, runs SQL `GROUP BY` / `WHERE` summaries, and generates an interactive **HTML & CSS dashboard report** that opens directly in any browser — no complex frameworks or server setup required.

## Tech Stack
- **Python 3** — CLI menu, file handling, HTML report generation
- **SQL (SQLite)** — Built-in relational database, schema creation, `GROUP BY`, `AVG/MIN/MAX`, parameterized `LIKE` and `WHERE` queries
- **Pandas** — CSV loading, data cleaning, missing value checks, filtering, `value_counts`, Top-N tables
- **NumPy** — `np.select` / `np.where` classification rules, mean, median, standard deviation, min, max, 75th percentile
- **HTML & CSS** — Responsive dashboard, KPI cards, CSS bar charts, searchable/filterable compound table

## Project Structure
```text
chemdata-analyzer/
├── data/
│   └── compounds.csv       # 36 common chemical compounds (real handbook values)
├── sql/
│   └── queries.sql         # Standalone reference SQL queries
├── report/
│   ├── index.html          # Generated dashboard report
│   └── style.css           # Generated stylesheet
├── config.py               # Single place to edit colors, titles, and thresholds
├── database.py             # SQLite setup, parameterized SQL queries, CRUD helpers
├── analysis.py             # Pandas cleaning & NumPy calculations
├── report_generator.py     # Builds report/index.html and report/style.css
├── main.py                 # Interactive menu & --report runner
└── requirements.txt        # pandas & numpy
```

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Generate the dashboard report in one command:
   ```bash
   python main.py --report
   ```

3. Or open the interactive menu (view stats, add/search/filter/delete compounds, regenerate report):
   ```bash
   python main.py
   ```

4. Open `report/index.html` in any web browser to view the dashboard!

## Easy Customizations
Open `config.py` to change behavior in one line and re-run `python main.py --report`:
- `ROOM_TEMP_C = 25.0` — Change room temperature to re-classify Solids, Liquids, and Gases
- `ACIDIC_PH_MAX = 6.5` / `BASIC_PH_MIN = 7.5` — Adjust pH classification thresholds
- `HIGH_MW_THRESHOLD = 100.0` — Adjust the heavy vs. light molecular weight cutoff
- `PRIMARY_COLOR` / `ACCENT_COLOR` — Change the dashboard theme color
- `TOP_N = 5` — Show Top 3, Top 5, or Top 10 compounds in the summary tables

## Dataset Notes
- Molecular weights (g/mol), melting points (°C), and boiling points (°C) are standard textbook values for 36 common compounds.
- `boiling_point_c` is intentionally blank for solids that decompose before boiling (e.g., Citric Acid, Glucose, Calcium Carbonate).
- `ph_approx` shows approximate dilute aqueous pH for soluble compounds (blank for insoluble or non-dissociating compounds). This also demonstrates real-world missing-value handling in Pandas.

## Author
**Nitin Agarwal** — MCA (AI & Machine Learning, Pursuing), Amity University | M.Sc. Chemistry  
GitHub: [Nitin2545-git](https://github.com/Nitin2545-git)
