import pandas as pd
def analyze_sales(csv_path):
    df = pd.read_csv(csv_path, parse_dates=['date'])
    # Basic cleaning
    df = df.dropna(subset=['product', 'units', 'price'])
    df['units'] = df['units'].astype(int)
    df['price'] = df['price'].astype(float)
    df['sales'] = df['units'] * df['price']
    # Summary
    total_sales = df['sales'].sum()
    by_product = df.groupby('product')['sales'].sum().sort_values(ascending=False)
    by_month = df.set_index('date').resample('M')['sales'].sum()
    top_categories = df.groupby('category')['sales'].sum().sort_values(ascending=False)
    # Save summaries
    by_product.to_csv("by_product.csv")
    by_month.to_csv("by_month.csv")
    top_categories.to_csv("by_category.csv")
    print(f"Total sales: {total_sales}")
    print("Top products:")
    print(by_product.head(10))
    return {
        "total_sales": total_sales,
        "by_product": by_product,
        "by_month": by_month,
        "top_categories": top_categories
    }
if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python data_analysis.py sales.csv")
    else:
        analyze_sales(sys.argv[1])