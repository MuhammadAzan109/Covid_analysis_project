# COVID-19 Data Exploration in SQL

An exploratory analysis of global COVID-19 cases, deaths and vaccinations, written in **T-SQL (Microsoft SQL Server)**. The project works through infection rates, death rates and vaccination progress by country, and finishes by preparing a view for use in a visualization tool such as Tableau or Power BI.

![Analysis workflow](visuals/analysis_workflow.png)

## Skills Demonstrated

- Data exploration and filtering (`SELECT`, `WHERE`, `ORDER BY`)
- Aggregate functions (`SUM`, `MAX`) with `GROUP BY`
- Calculated columns and percentages
- Data type conversion (`CAST`, `CONVERT`)
- Table joins (`JOIN`)
- Window functions (`SUM() OVER (PARTITION BY ... ORDER BY ...)`)
- Common Table Expressions (CTEs)
- Temporary tables
- Creating views for visualization

## Repository Structure

```
covid-sql-analysis/
├── sql/
│   └── covid_analysis.sql        # All queries used in the analysis
├── data/
│   ├── README.md                 # Data source, how to download and import
│   ├── raw/                      # Place downloaded files here (ignored by Git)
│   └── processed/                # Exports of query results (ignored by Git)
├── docs/
│   ├── data_dictionary.md        # Columns used and how they are used
│   ├── methodology.md            # Approach, formulas and assumptions
│   └── query_catalog.md          # Section-by-section guide to the SQL file
├── reports/
│   └── covid_analysis_report.md  # Report to complete with your own results
├── visuals/
│   ├── analysis_workflow.png     # Workflow diagram
│   ├── data_model.png            # Tables and join diagram
│   ├── dashboard_screenshots/    # Add Tableau / Power BI screenshots here
│   └── query_results/            # Add SSMS result screenshots here
├── .gitignore
├── LICENSE
└── README.md
```

## Data Model

![Data model](visuals/data_model.png)

Two tables in a database named `Portfolio_Project` are joined on `location` and `date`:

| Table | Description |
|---|---|
| `CovidDeaths` | Daily cases, deaths and population by location |
| `CovidVaccinations` | Daily vaccination figures by location |

See [`docs/data_dictionary.md`](docs/data_dictionary.md) for the columns used.

## Analysis Overview

1. **Initial exploration** of the `CovidDeaths` table.
2. **Total cases vs total deaths**: death percentage over time (filtered for Pakistan).
3. **Total cases vs population**: percentage of the population infected over time.
4. **Highest infection rate** per country relative to population.
5. **Highest death count** per country.
6. **Breakdown by continent / location** of the highest death counts.
7. **Global numbers**: total cases, total deaths and overall death percentage.
8. **Population vs vaccinations**: rolling count of people vaccinated using a window function.
9. **CTE** (`PopvsVac`) to calculate the rolling percentage vaccinated.
10. **Temp table** (`#PercentPopulationVaccinated`) for the same calculation.
11. **View** (`PercentPopulationVaccinated`) for later visualization.

A detailed walkthrough is in [`docs/query_catalog.md`](docs/query_catalog.md), and formulas are in [`docs/methodology.md`](docs/methodology.md).

## How to Run

1. Install **SQL Server** and **SQL Server Management Studio (SSMS)** or Azure Data Studio.
2. Create a database named `Portfolio_Project`.
3. Download the datasets (see [`data/README.md`](data/README.md)) and import them as `CovidDeaths` and `CovidVaccinations`.
4. Open `sql/covid_analysis.sql` and run it section by section.

## Results and Report

Findings, screenshots and conclusions go in [`reports/covid_analysis_report.md`](reports/covid_analysis_report.md). Add dashboard images to `visuals/dashboard_screenshots/` and link them here once you have them.

## Tools

- Microsoft SQL Server
- SQL Server Management Studio (SSMS)
- Tableau / Power BI (optional, for the final visualization)

## Author

**Muhammad Azan** | 

## License

Released under the MIT License. See [`LICENSE`](LICENSE).
