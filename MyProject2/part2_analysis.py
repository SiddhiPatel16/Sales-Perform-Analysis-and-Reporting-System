import pandas as pd


# STEP 1: LOAD CLEANED DATA

df = pd.read_csv("Final_Orders_Cleaned.csv")
# Convert numeric columns to proper types
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["Discount"] = pd.to_numeric(df["Discount"], errors="coerce")

# Fill any conversion NaNs with 0
df.fillna(0, inplace=True)

print("Cleaned data loaded")
print(df.head())


# STEP 2: SALES PERFORMANCE METRICS

total_sales = df["Sales"].sum()
total_quantity = df["Quantity"].sum()
total_profit = df["Profit"].sum()
avg_sales_per_order = df.groupby("Order ID")["Sales"].sum().mean()
profit_margin = total_profit / total_sales

print("\n--- SALES PERFORMANCE ---")
print("Total Sales:", total_sales)
print("Total Quantity Sold:", total_quantity)
print("Total Profit:", total_profit)
print("Average Sales per Order:", avg_sales_per_order)
print("Overall Profit Margin:", profit_margin)


# STEP 3: TOP PERFORMANCE ANALYSIS

top_products_sales = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10)
top_products_quantity = df.groupby("Product Name")["Quantity"].sum().sort_values(ascending=False).head(10)
top_customers = df.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False).head(10)

print("\n--- TOP 10 PRODUCTS BY SALES ---")
print(top_products_sales)

print("\n--- TOP 10 PRODUCTS BY QUANTITY ---")
print(top_products_quantity)

print("\n--- TOP 10 CUSTOMERS BY SALES ---")
print(top_customers)


# STEP 4: GEOGRAPHICAL ANALYSIS

sales_by_state = df.groupby("State")[["Sales", "Profit"]].sum().sort_values("Sales", ascending=False)
sales_by_city = df.groupby("City")[["Sales", "Profit"]].sum().sort_values("Sales", ascending=False)
sales_by_region = df.groupby("Region")[["Sales", "Profit"]].sum()

print("\n--- SALES BY STATE ---")
print(sales_by_state.head())

print("\n--- SALES BY CITY ---")
print(sales_by_city.head())

print("\n--- SALES BY REGION ---")
print(sales_by_region)


# STEP 5: CATEGORY & SUB-CATEGORY ANALYSIS

category_analysis = df.groupby("Category")[["Sales", "Quantity"]].sum()
sub_category_analysis = df.groupby("Sub-Category")[["Sales", "Quantity"]].sum()

print("\n--- CATEGORY ANALYSIS ---")
print(category_analysis)

print("\n--- SUB-CATEGORY ANALYSIS ---")
print(sub_category_analysis)


# STEP 6: SALES REPRESENTATIVE PERFORMANCE

rep_performance = df.groupby("Person")[["Sales", "Profit"]].sum()

print("\n--- SALES REP PERFORMANCE ---")
print(rep_performance)


# STEP 7: RETURN ANALYSIS

total_orders = df["Order ID"].nunique()
returned_orders = df[df["IsReturned"] == 1]["Order ID"].nunique()
return_rate = returned_orders / total_orders

returns_by_product = df.groupby("Product Name")["IsReturned"].mean().sort_values(ascending=False)

print("\n--- RETURN ANALYSIS ---")
print("Total Orders:", total_orders)
print("Returned Orders:", returned_orders)
print("Return Rate:", return_rate)

print("\n--- PRODUCTS WITH HIGH RETURN RATE ---")
print(returns_by_product.head(10))


# STEP 8: SAVE SUMMARY FILES 

sales_by_region.to_csv("Sales_By_Region.csv")
category_analysis.to_csv("Category_Analysis.csv")


