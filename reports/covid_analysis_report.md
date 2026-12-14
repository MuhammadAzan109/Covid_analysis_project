# COVID-19 Data Exploration: Analysis Report

**Author:** <YOUR NAME>  
**Tools:** Microsoft SQL Server, SSMS  
**Code:** [`sql/covid_analysis.sql`](../sql/covid_analysis.sql)

> This report is a ready-made structure. Run each query, then replace every `TODO` with your own results and add a screenshot to `visuals/query_results/`.

## 1. Objective

Use SQL to explore global COVID-19 cases, deaths and vaccinations, and to prepare data for a dashboard.

Questions the analysis answers:

1. How likely was death among confirmed cases in Pakistan over time?
2. What share of each country's population was infected?
3. Which countries had the highest infection rates and the highest death counts?
4. What were the global totals?
5. How did vaccination progress relative to population?

## 2. Data

Two tables, `CovidDeaths` and `CovidVaccinations`, joined on `location` and `date`. See [`docs/data_dictionary.md`](../docs/data_dictionary.md) and [`data/README.md`](../data/README.md).

- Source: TODO
- Date range covered: TODO
- Number of rows in each table: TODO

## 3. Methodology

Summarised in [`docs/methodology.md`](../docs/methodology.md): ratios per location and date, `MAX` and `SUM` aggregates, a join between the two tables, and a rolling window total reused through a CTE, a temp table and a view.

## 4. Findings

### 4.1 Death percentage in Pakistan

- Query: *Total cases vs total deaths*
- Result: TODO (for example the latest death percentage and how it changed over time)
- Screenshot: `visuals/query_results/death_percentage_pakistan.png`

### 4.2 Share of population infected

- Query: *Total cases vs population*
- Result: TODO
- Screenshot: TODO

### 4.3 Highest infection rates

- Query: *Countries with highest infection rate compared to population*
- Top 5 countries: TODO
- Screenshot: TODO

### 4.4 Highest death counts

- Query: *Countries with highest death count*
- Top 5 countries: TODO
- Screenshot: TODO

### 4.5 Global numbers

- Total cases: TODO
- Total deaths: TODO
- Overall death percentage: TODO

### 4.6 Vaccination progress

- Queries: rolling vaccinations, CTE, temp table, view
- Result: TODO (for example the percentage vaccinated for a few countries on the latest date)
- Screenshot: TODO

## 5. Dashboard

Add your Tableau or Power BI screenshot here once it is built from the `PercentPopulationVaccinated` view and the other queries:

```markdown
![Dashboard](../visuals/dashboard_screenshots/dashboard.png)
```

## 6. Limitations

- Counts depend on each country's testing and reporting practices.
- Death percentage uses confirmed cases only.
- Rolling vaccination totals count doses, so percentages can exceed 100% where people received several doses.
- Some queries group by `location`, which can include aggregate rows unless `continent is not null` is applied.

## 7. Conclusion

TODO: two or three sentences summarising what you learned and what you would do next (for example, building the dashboard or adding more countries to compare).
