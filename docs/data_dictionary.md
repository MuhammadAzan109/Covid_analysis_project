# Data Dictionary

Columns used by `sql/covid_analysis.sql`.

## CovidDeaths

| Column | Description | Notes |
|---|---|---|
| `continent` | Continent of the location | Null for rows that are aggregates (for example a whole continent); queries use `continent is not null` to keep countries only |
| `location` | Country or region name | Used for grouping and joining |
| `date` | Date of the record | Used for ordering and joining |
| `population` | Population of the location | Used as the denominator for infection and vaccination percentages |
| `total_cases` | Cumulative confirmed cases | Used for death percentage and infection percentage |
| `new_cases` | New cases on that date | Summed for global totals |
| `total_deaths` | Cumulative deaths | Cast to `int` in several queries |
| `new_deaths` | New deaths on that date | Cast to `int` and summed for global totals |

## CovidVaccinations

| Column | Description | Notes |
|---|---|---|
| `location` | Country or region name | Join key |
| `date` | Date of the record | Join key |
| `new_vaccinations` | New vaccine doses given on that date | Converted to `int` and summed with a window function |

## Derived columns

| Name | Formula |
|---|---|
| `DeathsPercentage` | `total_deaths / total_cases * 100` |
| `PercentPopulationInfected` | `total_cases / population * 100` |
| `HighestInfectionCount` | `MAX(total_cases)` per location |
| `HighestDeathCount` / `TotalDeathsCount` | `MAX(CAST(total_deaths AS int))` per location |
| `Deathpercentage` (global) | `SUM(new_deaths) / SUM(new_cases) * 100` |
| `RollingPeopleVaccinated` | Running `SUM(new_vaccinations)` partitioned by location, ordered by date |
| Percent vaccinated | `RollingPeopleVaccinated / population * 100` |
