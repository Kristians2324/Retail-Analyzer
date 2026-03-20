# Retail Data Analysis Project

This project performs a comprehensive analysis of a retail dataset using **Python and NumPy**. It demonstrates end-to-end data processing, from cleaning and outlier handling to identifying key business trends.

## Features

- **Data Loading**: Leverages NumPy's structured arrays to handle mixed-type CSV data efficiently.
- **Data Cleaning**:
  - **Missing Values**: Automatically removes records with missing sales and imputes missing customer ages using the median value.
  - **Active Outlier Handling**: Identifies and removes outliers (Z-score > 3) to ensure statistical accuracy.
- **Statistical Analysis**: Calculates revenue metrics (Total, Average, Median) and variance on the cleaned dataset.
- **Performance Breakdown**:
  - **Categorical**: Identifies top-performing product categories.
  - **Regional**: Analyzes sales distribution across geographical regions.
- **Trend Identification**: Implements time-series aggregation to track monthly sales performance and calculate overall growth.

## Key Findings (Cleaned Data)

Based on the analysis of `fake_retail_data.csv` (after removing 6 extreme outliers):

1.  **Revenue Performance**:
    - **Total Revenue**: $247,156.66
    - **Average Sale**: $261.82
    - **Median Sale**: $270.29
2.  **Top Performers**:
    - **Leading Category**: **Clothing** ($53,868.49) is the top revenue generator.
    - **Leading Region**: **North** ($67,125.02) remains the strongest market.
3.  **Growth & Trends**:
    - The analysis identified a **-3.6%** sales growth between January and December 2023.
    - Peak sales months were observed in **May** ($26,039) and **August** ($26,368).
4.  **Data Quality**:
    - Successfully processed 1,000 initial records, resulting in 944 high-quality data points after cleaning and outlier removal.

## How to Run

Ensure you have Python and NumPy installed. Run the analysis script from the terminal:

```bash
python analyse_retail.py
```

## Requirements

- Python 3.x
- NumPy
