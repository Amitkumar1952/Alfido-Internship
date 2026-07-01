# Task 3: Data Analysis with Pandas

## 📌 Goal
Demonstrate data analysis skills using Pandas — loading data, cleaning it, and extracting business insights.

## 🛠️ Tech Used
- Python 3
- Pandas

## ✨ Features
- Load and inspect a CSV dataset (`sales_data.csv`)
- Clean missing values (quantity, price) using median-based filling
- Remove invalid records (e.g. negative quantity)
- Filter data (by region, by high-value orders)
- Group and aggregate data (revenue by region, quantity by product, average revenue by product)
- Save the cleaned dataset to a new CSV file
- Print a plain-language insight summary

## 📂 Project Structure
```
task3_pandas/
│
├── data_analysis.py         # Main script
├── sales_data.csv           # Raw sample sales dataset (with intentional issues)
├── cleaned_sales_data.csv   # Generated after running the script
└── sample_output.txt        # Sample terminal output from a run
```

## ▶️ How to Run
1. Install pandas:
   ```
   pip install pandas
   ```
2. Run the script:
   ```
   python data_analysis.py
   ```
3. The terminal will print, in order:
   - Raw data preview
   - Missing values report
   - Cleaned data preview
   - Filtered results (North region orders, high-value orders)
   - Grouped/aggregated results (revenue by region, quantity by product, avg revenue by product)
   - A final plain-language insight summary

## 📊 Dataset
`sales_data.csv` is a sample sales dataset with 15 orders across 4 products (Laptop, Mouse, Keyboard, Monitor) and 4 regions. It intentionally includes:
- A missing `quantity` value
- A missing `price` value
- One invalid (negative) `quantity` value

This makes it useful for demonstrating real-world data cleaning steps.

## 🧠 Key Insights from the Analysis
- The dataset had missing and invalid values that were cleaned using median-based filling and row filtering.
- The North region generated the highest total revenue.
- Mouse was the best-selling product by quantity, while Laptops had the highest average revenue per order due to their high unit price.

## 📸 Sample Output
See `sample_output.txt` for the full run, or the screenshots below.

### Terminal Output
![Terminal Output](screenshots/terminal_output.png)

### Cleaned CSV Generated
![Cleaned CSV](screenshots/cleaned_csv.png)