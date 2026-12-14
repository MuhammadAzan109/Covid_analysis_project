# Methodology

## Objective

Explore how COVID-19 spread and affected different countries, and how vaccination progressed relative to population, using SQL.

## Approach

1. Inspect both tables and choose the columns needed.
2. Compute ratios per location and date (death rate, infection rate).
3. Aggregate with `MAX` per location to find peak values, and rank countries.
4. Aggregate with `SUM` for global totals.
5. Join the deaths and vaccinations tables on `location` and `date`.
6. Use a window function to calculate a running total of vaccinations per location.
7. Reuse that calculation three ways: a CTE, a temp table and a view.

## Key formulas

- **Death percentage** = total deaths / total cases x 100. This is the share of confirmed cases that ended in death, so it reflects *confirmed* cases only.
- **Infection percentage** = total cases / population x 100.
- **Rolling vaccinated** = cumulative sum of `new_vaccinations` over date within each location.

## Why CTE, temp table and view?

A column created in the same `SELECT` cannot be used in a later calculation. To divide `RollingPeopleVaccinated` by `population`, the result has to be wrapped first:

| Technique | Scope |
|---|---|
| CTE | Exists for one statement only |
| Temp table | Exists for the session |
| View | Stored in the database, ready for Tableau / Power BI |

## Assumptions and limitations

- Case and death counts depend on each country's testing and reporting, so comparisons between countries should be made with care.
- Vaccination figures are doses reported per day, so a rolling total of doses can exceed population when people receive more than one dose. The percentage should be read as doses relative to population, not as a share of people fully vaccinated.
- Filtering with `continent is not null` removes aggregate rows such as continents or income groups.
