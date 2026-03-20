"""
Retail Data Analysis Script (NumPy Only)
========================================
Analyses fake_retail_data.csv using only Python and NumPy.
Handles missing values, removes outliers, and identifies key trends.
"""

import os
import numpy as np

# -----------------------------
# Configuration
# -----------------------------
csv_file = "fake_retail_data.csv"

# -----------------------------
# Helper Functions
# -----------------------------

def clean_data(data):
    """
    Cleans the data by handling missing values and outliers.
    Returns: (cleaned_data, outliers_removed_count)
    """
    # 1. Handle Missing Sales
    # We remove rows with NaN sales as they can't be analyzed
    valid_sales_mask = ~np.isnan(data['Sales'])
    data = data[valid_sales_mask]
    
    # 2. Handle Missing Customer_Age
    # Fill missing ages with the median age
    ages = data['Customer_Age']
    median_age = np.nanmedian(ages)
    data['Customer_Age'][np.isnan(ages)] = median_age
    
    # 3. Handle Missing Categorical Values
    # Since it's a structured array, we'll replace empty strings with "Unknown"
    for col in ['Product_Category', 'Customer_Gender', 'Region']:
        col_data = data[col]
        data[col][col_data == ''] = 'Unknown'
        
    # 4. Active Outlier Handling
    # We define outliers as values with Z-score > 3 and REMOVE them to clean the dataset
    sales = data['Sales']
    mean_sales = np.mean(sales)
    std_sales = np.std(sales)
    z_scores = (sales - mean_sales) / std_sales
    
    clean_mask = np.abs(z_scores) <= 3
    cleaned_data = data[clean_mask]
    outliers_removed = len(data) - len(cleaned_data)
        
    return cleaned_data, outliers_removed

def analyze_monthly_trend(data):
    """
    Groups sales by month to identify time-series trends using NumPy.
    """
    # Extract Year-Month strings from Date (YYYY-MM-DD)
    # Date column is U10 (strings)
    dates = data['Date']
    months = np.array([d[:7] for d in dates]) # Slice first 7 chars: "YYYY-MM"
    
    unique_months, month_indices = np.unique(months, return_inverse=True)
    monthly_sales = np.zeros(len(unique_months))
    
    for i in range(len(unique_months)):
        monthly_sales[i] = np.sum(data['Sales'][month_indices == i])
        
    return unique_months, monthly_sales

def summarize_by_category(data):
    """
    Summarizes sales by product category.
    """
    categories, indices = np.unique(data['Product_Category'], return_inverse=True)
    category_sales = np.zeros(len(categories))
    for i in range(len(categories)):
        category_sales[i] = np.sum(data['Sales'][indices == i])
    return categories, category_sales

# -----------------------------
# Main Analysis
# -----------------------------

def run_analysis():
    if not os.path.exists(csv_file):
        print(f"Error: {csv_file} not found.")
        return

    print("Loading data...")
    # Loading as a structured array with mixed types
    data = np.genfromtxt(csv_file, delimiter=',', dtype=None, names=True, encoding='utf-8', 
                         missing_values='', filling_values=np.nan)

    initial_count = len(data)
    print(f"Initial data size: {initial_count}")

    # Data Cleaning (Handling missing values AND outliers)
    print("Cleaning data and removing outliers...")
    cleaned_data, outliers_count = clean_data(data)
    final_count = len(cleaned_data)
    print(f"Outliers removed: {outliers_count}")
    print(f"Final clean data size: {final_count}")

    sales = cleaned_data['Sales']

    # Basic Statistics
    print("\n===== Sales Statistics (Cleaned) =====")
    total_sales = np.sum(sales)
    mean_sales = np.mean(sales)
    median_sales = np.median(sales)
    std_sales = np.std(sales)
    min_sales = np.min(sales)
    max_sales = np.max(sales)

    print(f"Total Revenue:   {total_sales:,.2f}")
    print(f"Average Sale:    {mean_sales:,.2f}")
    print(f"Median Sale:     {median_sales:,.2f}")
    print(f"Std Deviation:   {std_sales:,.2f}")
    print(f"Min Sale:        {min_sales:,.2f}")
    print(f"Max Sale:        {max_sales:,.2f}")

    # Category Breakdown
    categories, category_sales = summarize_by_category(cleaned_data)
    print("\n===== Sales by Category =====")
    sorted_indices = np.argsort(category_sales)[::-1]
    for i in sorted_indices:
        print(f"{categories[i]:<15}: {category_sales[i]:,.2f}")

    # Regional Breakdown
    regions, region_indices = np.unique(cleaned_data['Region'], return_inverse=True)
    region_sales = np.zeros(len(regions))
    for i in range(len(regions)):
        region_sales[i] = np.sum(cleaned_data['Sales'][region_indices == i])
    
    print("\n===== Sales by Region =====")
    sorted_region_indices = np.argsort(region_sales)[::-1]
    for i in sorted_region_indices:
        print(f"{regions[i]:<15}: {region_sales[i]:,.2f}")

    # Time-Series Trend
    print("\n===== Monthly Sales Trend =====")
    months, monthly_sales = analyze_monthly_trend(cleaned_data)
    # Sort by month chronologically
    sort_idx = np.argsort(months)
    for i in sort_idx:
        print(f"{months[i]}: {monthly_sales[i]:,.2f}")

    # Key Findings Summary
    print("\n===== Key Findings Summary =====")
    print(f"1.  Data Cleaning: Successfully handled missing values and removed {outliers_count} outliers.")
    print(f"2.  Revenue: Total revenue for the period is {total_sales:,.2f}.")
    top_cat = categories[np.argmax(category_sales)]
    print(f"3.  Top Performer: '{top_cat}' is the leading product category.")
    top_region = regions[np.argmax(region_sales)]
    print(f"4.  Regional Leader: '{top_region}' generates the highest sales volume.")
    
    # Growth Calculation (First vs Last Month)
    if len(monthly_sales) >= 2:
        growth = ((monthly_sales[-1] - monthly_sales[0]) / monthly_sales[0]) * 100
        print(f"5.  Growth: Overall sales growth from {months[0]} to {months[-1]} is {growth:+.1f}%.")

if __name__ == "__main__":
    run_analysis()
