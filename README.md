# Country-Wise Netflix Content Analysis

## Project Overview

This project analyses Netflix content across different countries using Python. It focuses on identifying top content-producing countries, comparing movies and TV shows, and generating business insights through data analysis and visualization.

## Project Objectives

- Extract and clean country information.
- Handle missing country values.
- Calculate content counts by country.
- Identify the top 10 content-producing countries.
- Compare movies and TV shows across countries.
- Generate business insights and ranking reports.

## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn
- OpenPyXL
- Microsoft Excel
- Visual Studio Code

## Dataset

The dataset contains 8,790 Netflix titles with information including:

- Show ID
- Title
- Content Type
- Director
- Country
- Date Added
- Release Year
- Rating
- Duration
- Genre

## Project Workflow

1. Import required libraries.
2. Load the Excel dataset.
3. Clean country information.
4. Separate multiple countries using split() and explode().
5. Aggregate content counts using GroupBy.
6. Rank countries by content count.
7. Generate visualizations.
8. Export the country ranking report.

## Key Findings

- United States ranks first with 3,240 titles.
- India ranks second with 1,057 titles.
- United Kingdom ranks third with 638 titles.
- The dataset represents 85 known countries.
- India has 976 movies and 81 TV shows.
- Japan and South Korea have more TV shows than movies in this dataset.

## Visualizations

### Top 10 Content-Producing Countries

![Country Ranking](screenshots/country_ranking.png)

### Country Content Distribution

![Country Distribution](screenshots/country_distribution.png)

### Movies vs TV Shows

![Movies vs TV Shows](screenshots/movies_vs_tvshows.png)

## Business Insights

- The United States dominates content production in the dataset.
- India has strong movie representation.
- Country-wise analysis can support content acquisition strategies.
- Regional content patterns can help identify potential investment opportunities.

## Skills Demonstrated

- Data Cleaning
- Data Aggregation
- Pandas GroupBy
- Data Visualization
- Exploratory Data Analysis
- Business Analytics
- Ranking Reports

## How to Run

### 1. Install dependencies

```bash
python -m pip install pandas matplotlib seaborn openpyxl
```

### 2. Run the program

```bash
python task3.py
```

## Output

- Country-wise content ranking
- Top 10 countries bar chart
- Country distribution pie chart
- Movies vs TV Shows comparison
- CSV ranking report

## Conclusion

This project demonstrates how Python and data analytics can be used to understand Netflix's country-wise content production patterns and generate meaningful business insights.

---

Developed as part of a Data Analytics Internship Project.