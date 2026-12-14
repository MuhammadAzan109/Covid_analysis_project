# Query Catalog

A guide to each section of `sql/covid_analysis.sql`.

| # | Section | Purpose | Main techniques |
|---|---|---|---|
| 1 | Select all from `CovidDeaths` | Inspect the data | `SELECT *`, `ORDER BY 3,4` |
| 2 | Core columns | Narrow to location, date, cases, deaths, population | Column selection |
| 3 | Total cases vs total deaths | Death percentage over time for Pakistan | Calculated column, `LIKE` |
| 4 | Total cases vs population | Percentage of population infected over time | Calculated column |
| 5 | Highest infection rate | Peak infection count and percentage per country | `MAX`, `GROUP BY`, `ORDER BY ... DESC` |
| 6 | Highest death count | Maximum deaths per country | `CAST`, `MAX`, `GROUP BY`, `WHERE continent is not null` |
| 7 | Breakdown by continent | Highest death counts, grouped by `location` | `MAX`, `GROUP BY` |
| 8 | Global numbers | Total cases, total deaths, death percentage worldwide | `SUM`, `CAST` |
| 9 | Population vs vaccinations | Rolling total of vaccinations per location | `JOIN`, window function |
| 10 | CTE `PopvsVac` | Percentage of population vaccinated | CTE |
| 11 | Temp table `#PercentPopulationVaccinated` | Same calculation, stored in a temp table | `DROP TABLE IF EXISTS`, `CREATE TABLE`, `INSERT INTO` |
| 12 | View `PercentPopulationVaccinated` | Store data for visualization | `CREATE VIEW` |

## Notes for readers

- Section 7 is labelled as a continent breakdown, but it groups by `location` with a `continent is not null` filter. Continent-level totals would group by `continent` instead.
- In section 11 the `continent is not null` filter is commented out, so the temp table can include aggregate rows, unlike the CTE and the view.
