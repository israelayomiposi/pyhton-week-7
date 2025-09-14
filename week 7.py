import pandas as pd

# Step 1: Load the CSV file
data = pd.read_csv("sales_data.csv")

# Step 2: Calculate total revenue
total_revenue = data["Revenue ($)"].sum()

# Step 3: Find the best-selling product (based on Quantity Sold)
best_selling_product = (
    data.groupby("Product")["Quantity Sold"].sum().idxmax()
)

# Step 4: Identify the day with the highest sales (based on revenue)
best_sales_day = (
    data.groupby("Date")["Revenue ($)"].sum().idxmax()
)

# Step 5: Save results to sales_summary.txt
with open("sales_summary.txt", "w") as f:
    f.write("📊 Sales Summary Report\n")
    f.write("=========================\n")
    f.write(f"Total Revenue: ${total_revenue:,.2f}\n")
    f.write(f"Best-Selling Product: {best_selling_product}\n")
    f.write(f"Highest Sales Day: {best_sales_day}\n")

# Step 6: Print insights in a user-friendly format
print("✅ Sales Analysis Completed!")
print("📊 Sales Summary Report")
print("=========================")
print(f"Total Revenue: ${total_revenue:,.2f}")
print(f"Best-Selling Product: {best_selling_product}")
print(f"Highest Sales Day: {best_sales_day}")
