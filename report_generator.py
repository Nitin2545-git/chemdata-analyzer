"""
report_generator.py - Generates a clean, responsive HTML & CSS report.
Uses pure HTML, CSS, and a tiny optional filter script (no frameworks needed!).
"""

from datetime import datetime
import html
import os
import pandas as pd
import config


STYLE_CSS = """/* report/style.css - Clean styling for ChemData Analyzer report */

:root {
  --primary: #0f766e;
  --accent: #0d9488;
  --bg: #f4f7f9;
  --card: #ffffff;
  --text: #1e293b;
  --muted: #64748b;
  --border: #e2e8f0;
  --high-bg: #fee2e2;
  --high-text: #b91c1c;
  --med-bg: #fef3c7;
  --med-text: #b45309;
  --low-bg: #dcfce7;
  --low-text: #15803d;
  --neutral-bg: #e2e8f0;
  --neutral-text: #334155;
  --acid-bg: #ffe4e6;
  --acid-text: #be123c;
  --base-bg: #dbeafe;
  --base-text: #1d4ed8;
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
  background-color: var(--bg);
  color: var(--text);
  line-height: 1.5;
}

.container {
  max-width: 1180px;
  margin: 0 auto;
  padding: 24px 20px 48px;
}

/* Header Banner */
.hero {
  background: linear-gradient(135deg, var(--primary), var(--accent));
  color: #ffffff;
  border-radius: 14px;
  padding: 28px 32px;
  margin-bottom: 24px;
  box-shadow: 0 8px 24px rgba(15, 118, 110, 0.16);
}

.hero-top {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  flex-wrap: wrap;
  gap: 12px;
}

.hero h1 {
  font-size: 2rem;
  font-weight: 700;
  letter-spacing: -0.02em;
}

.hero p {
  margin-top: 6px;
  opacity: 0.92;
  font-size: 1rem;
}

.author-badge {
  background: rgba(255, 255, 255, 0.18);
  padding: 8px 14px;
  border-radius: 999px;
  font-size: 0.85rem;
  font-weight: 600;
}

.rules-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 18px;
}

.rule-pill {
  background: rgba(255, 255, 255, 0.16);
  border: 1px solid rgba(255, 255, 255, 0.25);
  padding: 4px 12px;
  border-radius: 999px;
  font-size: 0.8rem;
}

/* KPI Cards */
.kpi-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
  gap: 16px;
  margin-bottom: 24px;
}

.kpi-card {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 18px 20px;
  box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
}

.kpi-label {
  font-size: 0.82rem;
  color: var(--muted);
  text-transform: uppercase;
  letter-spacing: 0.04em;
  font-weight: 600;
}

.kpi-value {
  font-size: 1.8rem;
  font-weight: 700;
  color: var(--primary);
  margin-top: 6px;
}

.kpi-note {
  font-size: 0.8rem;
  color: var(--muted);
  margin-top: 4px;
}

/* Two-column sections */
.grid-2 {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(340px, 1fr));
  gap: 20px;
  margin-bottom: 24px;
}

.card {
  background: var(--card);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 20px 22px;
  box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
}

.card h2 {
  font-size: 1.08rem;
  margin-bottom: 4px;
  color: var(--text);
}

.card .subtitle {
  font-size: 0.83rem;
  color: var(--muted);
  margin-bottom: 16px;
}

/* Horizontal CSS Bar Charts */
.bar-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.bar-row {
  display: grid;
  grid-template-columns: 105px 1fr 48px;
  align-items: center;
  gap: 10px;
  font-size: 0.9rem;
}

.bar-track {
  background: #e2e8f0;
  border-radius: 999px;
  height: 12px;
  overflow: hidden;
}

.bar-fill {
  background: var(--primary);
  height: 100%;
  border-radius: 999px;
}

.bar-fill.high { background: #dc2626; }
.bar-fill.medium { background: #d97706; }
.bar-fill.low { background: #16a34a; }
.bar-fill.acidic { background: #e11d48; }
.bar-fill.basic { background: #2563eb; }
.bar-fill.neutral { background: #0f766e; }
.bar-fill.muted { background: #94a3b8; }

.bar-count {
  text-align: right;
  font-weight: 600;
  color: var(--text);
}

/* Stat List */
.stat-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
}

.stat-item {
  background: var(--bg);
  border-radius: 8px;
  padding: 10px 12px;
}

.stat-item .label {
  font-size: 0.78rem;
  color: var(--muted);
}

.stat-item .val {
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--text);
}

/* Filter bar for main table */
.filter-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 14px;
}

.filter-bar input,
.filter-bar select {
  padding: 8px 12px;
  border: 1px solid var(--border);
  border-radius: 8px;
  font-size: 0.9rem;
  background: #ffffff;
  color: var(--text);
}

.filter-bar input {
  flex: 1;
  min-width: 220px;
}

/* Tables */
.table-wrap {
  overflow-x: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.88rem;
}

th, td {
  padding: 10px 10px;
  text-align: left;
  border-bottom: 1px solid var(--border);
  white-space: nowrap;
}

th {
  background: #f8fafc;
  color: var(--muted);
  font-weight: 600;
  font-size: 0.8rem;
  text-transform: uppercase;
  letter-spacing: 0.03em;
}

tbody tr:hover {
  background: #f8fafc;
}

td.use-col {
  white-space: normal;
  min-width: 180px;
  color: var(--muted);
}

.formula {
  font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
  font-weight: 600;
  color: var(--primary);
}

/* Badges */
.badge {
  display: inline-block;
  padding: 3px 9px;
  border-radius: 999px;
  font-size: 0.76rem;
  font-weight: 600;
}

.badge-high { background: var(--high-bg); color: var(--high-text); }
.badge-medium { background: var(--med-bg); color: var(--med-text); }
.badge-low { background: var(--low-bg); color: var(--low-text); }
.badge-acidic { background: var(--acid-bg); color: var(--acid-text); }
.badge-basic { background: var(--base-bg); color: var(--base-text); }
.badge-neutral { background: var(--neutral-bg); color: var(--neutral-text); }

.footer {
  text-align: center;
  color: var(--muted);
  font-size: 0.82rem;
  margin-top: 28px;
}

@media (max-width: 640px) {
  .hero { padding: 22px 20px; }
  .hero h1 { font-size: 1.55rem; }
  .stat-grid { grid-template-columns: 1fr; }
}
"""


def _esc(value):
    """Safely escape text for HTML output."""
    return html.escape(str(value))


def _fmt_num(value, suffix=""):
    """Format a float nicely, or show a dash when data is missing (NaN)."""
    if pd.isna(value):
        return "—"
    return f"{float(value):.1f}{suffix}"


def _badge(label, style_map):
    """Build a small pill badge HTML string."""
    css_class = style_map.get(label, "badge-neutral")
    return f'<span class="badge {css_class}">{_esc(label)}</span>'


def _render_bars(counts_dict, total, class_map=None):
    """Build pure HTML/CSS horizontal bar chart rows."""
    if not counts_dict or total == 0:
        return "<p>No data available.</p>"
    rows = []
    for label, count in counts_dict.items():
        pct = round((count / total) * 100, 1)
        extra_class = class_map.get(label, "") if class_map else ""
        rows.append(
            f"""
            <div class="bar-row">
              <span>{_esc(label)}</span>
              <div class="bar-track">
                <div class="bar-fill {extra_class}" style="width: {pct}%;"></div>
              </div>
              <span class="bar-count">{count}</span>
            </div>
            """
        )
    return "\n".join(rows)


def _render_category_sql_rows(category_df):
    """Rows for the SQL GROUP BY category summary table."""
    rows = []
    for _, row in category_df.iterrows():
        rows.append(
            f"""
            <tr>
              <td><strong>{_esc(row['category'])}</strong></td>
              <td>{int(row['compound_count'])}</td>
              <td>{row['avg_mw']:.2f}</td>
              <td>{row['min_mw']:.2f}</td>
              <td>{row['max_mw']:.2f}</td>
            </tr>
            """
        )
    return "\n".join(rows)


def _render_simple_rows(df, columns):
    """Generic helper to render small Top-N tables."""
    rows = []
    for _, row in df.iterrows():
        cells = []
        for col in columns:
            val = row[col]
            if col == "formula":
                cells.append(f'<td class="formula">{_esc(val)}</td>')
            elif col == "molecular_weight":
                cells.append(f"<td>{float(val):.2f}</td>")
            elif col == "ph_approx":
                cells.append(f"<td>{_fmt_num(val)}</td>")
            elif col == "hazard_level":
                cells.append(
                    f"<td>{_badge(val, {'High': 'badge-high', 'Medium': 'badge-medium', 'Low': 'badge-low'})}</td>"
                )
            else:
                cells.append(f"<td>{_esc(val)}</td>")
        rows.append(f"<tr>{''.join(cells)}</tr>")
    return "\n".join(rows)


def _render_all_compounds_rows(df):
    """Render the full searchable compound table."""
    hazard_map = {"High": "badge-high", "Medium": "badge-medium", "Low": "badge-low"}
    ph_map = {"Acidic": "badge-acidic", "Basic": "badge-basic", "Neutral": "badge-neutral", "N/A": "badge-neutral"}
    rows = []
    for _, row in df.iterrows():
        rows.append(
            f"""
            <tr data-category="{_esc(row['category'])}" data-hazard="{_esc(row['hazard_level'])}" data-state="{_esc(row['state_at_room_temp'])}">
              <td>{int(row['id'])}</td>
              <td><strong>{_esc(row['name'])}</strong></td>
              <td class="formula">{_esc(row['formula'])}</td>
              <td>{_esc(row['category'])}</td>
              <td>{float(row['molecular_weight']):.2f}</td>
              <td>{_esc(row['state_at_room_temp'])}</td>
              <td>{_fmt_num(row['melting_point_c'], ' °C')}</td>
              <td>{_fmt_num(row['boiling_point_c'], ' °C')}</td>
              <td>{_fmt_num(row['ph_approx'])}</td>
              <td>{_badge(row['ph_nature'], ph_map)}</td>
              <td>{_badge(row['hazard_level'], hazard_map)}</td>
              <td class="use-col">{_esc(row['common_use'])}</td>
            </tr>
            """
        )
    return "\n".join(rows)


def generate_html_report(df, stats, category_summary_df, hazard_summary_df):
    """Write report/style.css and report/index.html."""
    os.makedirs(config.REPORT_DIR, exist_ok=True)

    with open(config.REPORT_CSS_PATH, "w", encoding="utf-8") as css_file:
        css_file.write(STYLE_CSS)

    total = stats["total_compounds"]
    cat_counts = dict(zip(category_summary_df["category"], category_summary_df["compound_count"].astype(int)))
    hazard_counts = dict(zip(hazard_summary_df["hazard_level"], hazard_summary_df["total"].astype(int)))
    categories = sorted(df["category"].unique().tolist())
    category_options = "\n".join(
        f'<option value="{_esc(cat)}">{_esc(cat)}</option>' for cat in categories
    )
    generated_at = datetime.now().strftime("%d %b %Y, %I:%M %p")

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{_esc(config.REPORT_TITLE)} — {_esc(config.AUTHOR_NAME)}</title>
  <link rel="stylesheet" href="style.css">
  <style>
    /* Color overrides from config.py */
    :root {{
      --primary: {_esc(config.PRIMARY_COLOR)};
      --accent: {_esc(config.ACCENT_COLOR)};
    }}
  </style>
</head>
<body>
  <div class="container">
    <header class="hero">
      <div class="hero-top">
        <div>
          <h1>{_esc(config.REPORT_TITLE)}</h1>
          <p>{_esc(config.REPORT_SUBTITLE)}</p>
        </div>
        <div class="author-badge">Built by {_esc(config.AUTHOR_NAME)}</div>
      </div>
      <div class="rules-bar">
        <span class="rule-pill">Room Temp: {config.ROOM_TEMP_C:.0f} °C</span>
        <span class="rule-pill">Acidic: pH &lt; {config.ACIDIC_PH_MAX}</span>
        <span class="rule-pill">Basic: pH &gt; {config.BASIC_PH_MIN}</span>
        <span class="rule-pill">Heavy MW: &ge; {config.HIGH_MW_THRESHOLD:.0f} g/mol</span>
        <span class="rule-pill">Updated: {generated_at}</span>
      </div>
    </header>

    <!-- KPI Cards -->
    <section class="kpi-grid">
      <div class="kpi-card">
        <div class="kpi-label">Total Compounds</div>
        <div class="kpi-value">{total}</div>
        <div class="kpi-note">{stats['heavy_count']} heavy (&ge; {config.HIGH_MW_THRESHOLD:.0f} g/mol)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Avg Molecular Weight</div>
        <div class="kpi-value">{stats['mw_mean']}</div>
        <div class="kpi-note">g/mol (Median: {stats['mw_median']})</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">High Hazard</div>
        <div class="kpi-value">{stats['high_hazard_count']}</div>
        <div class="kpi-note">Require careful lab handling</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Acids / Bases</div>
        <div class="kpi-value">{stats['acidic_count']} / {stats['basic_count']}</div>
        <div class="kpi-note">Based on approximate aqueous pH</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Missing Data Handled</div>
        <div class="kpi-value">{stats['missing_boiling_points'] + stats['missing_ph_values']}</div>
        <div class="kpi-note">{stats['missing_boiling_points']} BP &bull; {stats['missing_ph_values']} pH blank values</div>
      </div>
    </section>

    <!-- Bar Charts -->
    <section class="grid-2">
      <div class="card">
        <h2>Compounds by Category (SQL GROUP BY)</h2>
        <p class="subtitle">Count of chemical compounds in each group</p>
        <div class="bar-list">
          {_render_bars(cat_counts, total)}
        </div>
      </div>

      <div class="card">
        <h2>Physical State at {config.ROOM_TEMP_C:.0f} °C (NumPy)</h2>
        <p class="subtitle">Calculated from melting point and boiling point</p>
        <div class="bar-list">
          {_render_bars(stats['state_counts'], total)}
        </div>
      </div>

      <div class="card">
        <h2>Hazard Level Breakdown (SQL GROUP BY)</h2>
        <p class="subtitle">Lab safety classification</p>
        <div class="bar-list">
          {_render_bars(hazard_counts, total, {'High': 'high', 'Medium': 'medium', 'Low': 'low'})}
        </div>
      </div>

      <div class="card">
        <h2>Aqueous pH Nature (NumPy)</h2>
        <p class="subtitle">Using thresholds from config.py</p>
        <div class="bar-list">
          {_render_bars(stats['ph_counts'], total, {'Acidic': 'acidic', 'Basic': 'basic', 'Neutral': 'neutral', 'N/A': 'muted'})}
        </div>
      </div>
    </section>

    <!-- SQL Table & NumPy Stats -->
    <section class="grid-2">
      <div class="card">
        <h2>Category Summary (SQL Query)</h2>
        <p class="subtitle">AVG, MIN, and MAX molecular weight (g/mol)</p>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Category</th>
                <th>Count</th>
                <th>Avg MW</th>
                <th>Min MW</th>
                <th>Max MW</th>
              </tr>
            </thead>
            <tbody>
              {_render_category_sql_rows(category_summary_df)}
            </tbody>
          </table>
        </div>
      </div>

      <div class="card">
        <h2>Numerical Summary (NumPy)</h2>
        <p class="subtitle">Key distribution numbers across the dataset</p>
        <div class="stat-grid">
          <div class="stat-item"><div class="label">MW Mean</div><div class="val">{stats['mw_mean']} g/mol</div></div>
          <div class="stat-item"><div class="label">MW Median</div><div class="val">{stats['mw_median']} g/mol</div></div>
          <div class="stat-item"><div class="label">MW Std Dev</div><div class="val">{stats['mw_std']} g/mol</div></div>
          <div class="stat-item"><div class="label">MW 75th Percentile</div><div class="val">{stats['mw_p75']} g/mol</div></div>
          <div class="stat-item"><div class="label">MW Min / Max</div><div class="val">{stats['mw_min']} / {stats['mw_max']}</div></div>
          <div class="stat-item"><div class="label">pH Mean (Range)</div><div class="val">{stats['ph_mean']} ({stats['ph_min']}–{stats['ph_max']})</div></div>
        </div>
      </div>
    </section>

    <!-- Top-N Lists -->
    <section class="grid-2">
      <div class="card">
        <h2>Top {config.TOP_N} Heaviest Compounds</h2>
        <p class="subtitle">Highest molecular weight (g/mol)</p>
        <div class="table-wrap">
          <table>
            <thead>
              <tr><th>Name</th><th>Formula</th><th>Category</th><th>MW</th><th>State</th></tr>
            </thead>
            <tbody>
              {_render_simple_rows(stats['heaviest'], ['name', 'formula', 'category', 'molecular_weight', 'state_at_room_temp'])}
            </tbody>
          </table>
        </div>
      </div>

      <div class="card">
        <h2>Top {config.TOP_N} Strongest Acids</h2>
        <p class="subtitle">Lowest approximate aqueous pH</p>
        <div class="table-wrap">
          <table>
            <thead>
              <tr><th>Name</th><th>Formula</th><th>pH</th><th>Hazard</th></tr>
            </thead>
            <tbody>
              {_render_simple_rows(stats['strongest_acids'], ['name', 'formula', 'ph_approx', 'hazard_level'])}
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- Full Searchable Table -->
    <section class="card">
      <h2>All Compounds Explorer (<span id="visible-count">{total}</span> of {total})</h2>
      <p class="subtitle">Type a name, formula, or filter by category, hazard, or state. Approximate aqueous pH is shown for soluble compounds (blank where not applicable).</p>
      <div class="filter-bar">
        <input type="text" id="searchInput" placeholder="Search by name, formula, or use (e.g., Acid, H2SO4, solvent)...">
        <select id="categoryFilter">
          <option value="">All Categories</option>
          {category_options}
        </select>
        <select id="hazardFilter">
          <option value="">All Hazard Levels</option>
          <option value="High">High</option>
          <option value="Medium">Medium</option>
          <option value="Low">Low</option>
        </select>
        <select id="stateFilter">
          <option value="">All States</option>
          <option value="Solid">Solid</option>
          <option value="Liquid">Liquid</option>
          <option value="Gas">Gas</option>
        </select>
      </div>
      <div class="table-wrap">
        <table id="compoundsTable">
          <thead>
            <tr>
              <th>ID</th>
              <th>Name</th>
              <th>Formula</th>
              <th>Category</th>
              <th>MW (g/mol)</th>
              <th>State</th>
              <th>MP</th>
              <th>BP</th>
              <th>pH</th>
              <th>Nature</th>
              <th>Hazard</th>
              <th>Common Use</th>
            </tr>
          </thead>
          <tbody>
            {_render_all_compounds_rows(df)}
          </tbody>
        </table>
      </div>
    </section>

    <footer class="footer">
      ChemData Analyzer &bull; Built with Python, SQLite (SQL), Pandas, NumPy, HTML &amp; CSS &bull; {_esc(config.AUTHOR_NAME)}
    </footer>
  </div>

  <!-- Tiny filter script so you can search/filter the table right in the browser -->
  <script>
    const searchInput = document.getElementById('searchInput');
    const categoryFilter = document.getElementById('categoryFilter');
    const hazardFilter = document.getElementById('hazardFilter');
    const stateFilter = document.getElementById('stateFilter');
    const rows = Array.from(document.querySelectorAll('#compoundsTable tbody tr'));
    const visibleCount = document.getElementById('visible-count');

    function applyFilters() {{
      const query = searchInput.value.toLowerCase().trim();
      const cat = categoryFilter.value;
      const haz = hazardFilter.value;
      const state = stateFilter.value;
      let shown = 0;

      rows.forEach(row => {{
        const textMatch = row.textContent.toLowerCase().includes(query);
        const catMatch = !cat || row.dataset.category === cat;
        const hazMatch = !haz || row.dataset.hazard === haz;
        const stateMatch = !state || row.dataset.state === state;
        const show = textMatch && catMatch && hazMatch && stateMatch;
        row.style.display = show ? '' : 'none';
        if (show) shown++;
      }});

      visibleCount.textContent = shown;
    }}

    searchInput.addEventListener('input', applyFilters);
    categoryFilter.addEventListener('change', applyFilters);
    hazardFilter.addEventListener('change', applyFilters);
    stateFilter.addEventListener('change', applyFilters);
  </script>
</body>
</html>
"""

    with open(config.REPORT_HTML_PATH, "w", encoding="utf-8") as html_file:
        html_file.write(html_content)

    return config.REPORT_HTML_PATH
