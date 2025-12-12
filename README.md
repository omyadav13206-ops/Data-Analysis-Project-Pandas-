# Data-Analysis-Project-Pandas-
Analyze a dataset, clean it, and generate summary statistics. Example uses a sample CSV schema
(sales.csv) with columns: date, product, category, units, price.
Approach: - Load CSV with pandas, parse dates. - Clean missing values, convert dtypes. - Compute summary:
total sales by product, monthly trends, top categories. - Save summary to CSV and show sample plots
(instructions).

Sample usage: $ python data_analysis.py sales.csv Total sales: 123456.78 Top products: productA 45678.90
productB 23456.00 ... Files saved: by_product.csv, by_month.csv, by_category.csv For plots: use matplotlib to
plot by_month and by_category         
