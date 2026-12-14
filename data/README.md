# Data

The raw data files are **not committed** to this repository (see `.gitignore`) because of their size.

## Source

> The data was taken from kaggle,you can use other sources as well.

## Files expected

| Table in SQL Server | Contents |
|---|---|
| `CovidDeaths` | Cases, deaths, population by location and date |
| `CovidVaccinations` | Vaccination figures by location and date |

If your download is a single file, split it into these two tables before importing, keeping `location` and `date` in both so they can be joined.

## Importing into SQL Server

1. In SSMS, create the database: `CREATE DATABASE Portfolio_Project;`
2. Right-click the database, then **Tasks > Import Flat File** (or **Import Data** for Excel files).
3. Import the deaths data as `CovidDeaths` and the vaccination data as `CovidVaccinations`.
4. Check the import: `SELECT TOP 10 * FROM Portfolio_Project.dbo.CovidDeaths;`

## Folders

- `raw/`: put the downloaded files here (ignored by Git)
- `processed/`: put CSV exports of query results here, for example for Tableau or Power BI (ignored by Git)
