# COVID-19 Data Exploration and Analysis Using SQL

## Project Overview

This project explores global COVID-19 data using Microsoft SQL Server to analyse infection rates, death counts, population impact, and vaccination progress across countries and continents.

The analysis uses two datasets, `CovidDeaths` and `CovidVaccinations`, to investigate the relationship between reported cases, deaths, population, and vaccination trends. SQL queries are used to extract meaningful insights through data aggregation, joins, window functions, Common Table Expressions (CTEs), temporary tables, and views.

## Project Objectives

- Analyse COVID-19 cases and death trends across countries.
- Calculate death percentages in relation to reported cases.
- Examine infection rates relative to total population.
- Identify countries with the highest infection rates.
- Compare COVID-19 death counts across countries and continents.
- Calculate global totals for reported cases and deaths.
- Analyse vaccination progress over time.
- Calculate cumulative vaccination figures using SQL window functions.
- Prepare vaccination data for further visualisation.

## Tools & Technologies

- **Microsoft SQL Server** – Database management and querying
- **SQL (T-SQL)** – Data exploration and analysis
- **SSMS** – SQL Server Management Studio
- **Window Functions** – Cumulative vaccination calculations
- **CTEs** – Structured analytical queries
- **Temporary Tables** – Intermediate data storage
- **SQL Views** – Preparing data for visualisation

## Dataset Description

The project uses two datasets:

### 1. CovidDeaths
Contains information related to:
- Continent and country
- Date
- Total cases
- New cases
- Total deaths
- Population

### 2. CovidVaccinations
Contains information related to:
- Country and date
- New vaccinations
- Vaccination progress over time

The datasets are stored in the `Portfolio_Project` database.

## Analysis Performed

### 1. COVID-19 Cases and Deaths
- Retrieved daily case and death statistics.
- Examined COVID-19 trends across different countries.
- Calculated death percentages relative to reported cases.
- Focused on Pakistan to examine its reported case and death trends.

### 2. Infection Rate Analysis
- Compared total reported cases with population.
- Calculated the percentage of the population reported as infected.
- Identified countries with the highest infection rates relative to population.

### 3. Death Count Analysis
- Identified countries with the highest recorded death counts.
- Compared death counts across countries and continents.
- Used aggregate functions and data type conversion for death-count calculations.

### 4. Global COVID-19 Statistics
- Calculated total reported cases globally.
- Aggregated reported deaths.
- Calculated the global death percentage using aggregate SQL functions.

### 5. Vaccination Progress Analysis
- Joined the COVID-19 deaths and vaccination datasets.
- Analysed new vaccinations over time.
- Used the `SUM()` window function to calculate rolling cumulative vaccinations for each country.
- Explored vaccination progress relative to population.

### 6. Advanced SQL Techniques
The project demonstrates the practical application of:

- INNER JOIN
- GROUP BY and ORDER BY
- Aggregate Functions: SUM(), MAX()
- Window Functions: SUM() OVER()
- Common Table Expressions (CTEs)
- Temporary Tables
- SQL Views
- CAST() and CONVERT()
- Filtering and conditional queries

## Project Structure

```text
COVID-19-SQL-Analysis/
│
├── README.md
│
├── sql/
│   └── covid_analysis.sql
│
└── data/
    └── README.md
```

## How to Run the Project

1. Install Microsoft SQL Server and SQL Server Management Studio (SSMS).
2. Create or restore a database named `Portfolio_Project`.
3. Import the COVID-19 deaths and vaccination datasets.
4. Ensure the tables are named:
   - `CovidDeaths`
   - `CovidVaccinations`
5. Open `covid_analysis.sql` in SQL Server Management Studio.
6. Execute the queries to explore the data and reproduce the analysis.

## Skills Demonstrated

- SQL Data Analysis
- Exploratory Data Analysis (EDA)
- Data Aggregation and Transformation
- Relational Database Joins
- Window Functions
- Common Table Expressions
- Temporary Tables and Views
- Population and Percentage Analysis
- Analytical Problem-Solving

## Conclusion

This project demonstrates how SQL can be used to explore large-scale public health datasets and investigate COVID-19 trends across countries and continents. Through structured queries and advanced SQL techniques, the analysis examines infection rates, death statistics, and vaccination progress, providing a foundation for data-driven exploration of the pandemic.

---

**Author:** Muhammad Azan  
**Field:** Data Science and Data Analytics  
**GitHub:** [MuhammadAzan109](https://github.com/MuhammadAzan109)
