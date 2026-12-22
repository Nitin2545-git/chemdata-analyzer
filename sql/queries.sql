-- sql/queries.sql
-- Handy standalone SQL queries for SQLite (compounds.db).
-- You can inspect, edit, or run any of these queries during an interview!

-- 1. Count compounds and average molecular weight per category
SELECT
    category,
    COUNT(*) AS compound_count,
    ROUND(AVG(molecular_weight), 2) AS avg_molecular_weight,
    ROUND(MIN(molecular_weight), 2) AS min_mw,
    ROUND(MAX(molecular_weight), 2) AS max_mw
FROM compounds
GROUP BY category
ORDER BY compound_count DESC;

-- 2. All High-hazard compounds sorted by molecular weight
SELECT name, formula, category, molecular_weight, ph_approx, water_solubility
FROM compounds
WHERE hazard_level = 'High'
ORDER BY molecular_weight DESC;

-- 3. Strongest acids (lowest aqueous pH)
SELECT name, formula, ph_approx, hazard_level, common_use
FROM compounds
WHERE ph_approx IS NOT NULL AND ph_approx < 6.5
ORDER BY ph_approx ASC;

-- 4. Strongest bases (highest aqueous pH)
SELECT name, formula, ph_approx, hazard_level, common_use
FROM compounds
WHERE ph_approx IS NOT NULL AND ph_approx > 7.5
ORDER BY ph_approx DESC;

-- 5. Compounds that are gases at room temperature (25 C)
SELECT name, formula, boiling_point_c, hazard_level
FROM compounds
WHERE boiling_point_c IS NOT NULL AND boiling_point_c < 25.0
ORDER BY boiling_point_c ASC;

-- 6. Hazard level distribution
SELECT
    hazard_level,
    COUNT(*) AS total
FROM compounds
GROUP BY hazard_level
ORDER BY total DESC;
