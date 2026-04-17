import pandas as pd
import matplotlib.pyplot as plt

# =====================================
# STEP 1: LOAD CLEANED DATA
# =====================================
df = pd.read_csv("Final_Orders_Cleaned.csv")

# Convert numeric columns
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")
df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

# Convert date column
df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")

df.fillna(0, inplace=True)

print("\nData loaded successfully for visualization")

# =====================================
# FUNCTIONS FOR EACH CHART
# =====================================

def sales_by_state():
    data = (
        df.groupby("State")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    # Convert to Lakhs
    sales_lakhs = data / 100000

   
    sales_percent = (sales_lakhs / sales_lakhs.max()) * 100

    plt.figure(figsize=(12, 5))
    bars = plt.bar(sales_percent.index, sales_percent.values)

    plt.title("Top 10 States by Sales (Relative Comparison)")
    plt.xlabel("State")
    plt.ylabel("Sales (% of Highest State)")

    plt.xticks(rotation=90)

    # Value labels
    for bar, val in zip(bars, sales_percent.values):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            val,
            f"{val:.1f}%",
            ha="center",
            va="bottom",
            fontsize=9
        )

    plt.tight_layout()
    plt.show()





def sales_by_category():
    data = (
        df.groupby("Category")["Sales"]
        .sum()
        .sort_values(ascending=False)
    )

    # Convert to Lakhs
    sales_lakhs = data / 100000

    # Normalize (percentage of highest category)
    sales_percent = (sales_lakhs / sales_lakhs.max()) * 100

    categories = sales_percent.index.astype(str).tolist()
    values = sales_percent.values.tolist()

    plt.figure(figsize=(8, 5))

    
    bars = plt.bar(categories, values, width=0.4)

    plt.title("Total Sales by Category (Relative Comparison)")
    plt.xlabel("Category")
    plt.ylabel("Sales (% of Highest Category)")

    # Value labels
    for bar, val in zip(bars, values):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            val,
            f"{val:.1f}%",
            ha="center",
            va="bottom",
            fontsize=10
        )

    plt.tight_layout()
    plt.show()



def sales_trend_over_time():
    # Convert Order Date safely
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")

    
    temp_df = df.dropna(subset=["Order Date"])

    
    temp_df = temp_df[
        (temp_df["Order Date"].dt.year >= 2014) &
        (temp_df["Order Date"].dt.year <= 2018)
    ]

    # Monthly aggregation
    monthly_sales = (
        temp_df
        .groupby(temp_df["Order Date"].dt.to_period("M"))["Sales"]
        .sum()
    )

    monthly_sales.index = monthly_sales.index.to_timestamp()

   
    sales_in_thousands = monthly_sales / 1000

    plt.figure(figsize=(12, 5))
    plt.plot(
        sales_in_thousands.index,
        sales_in_thousands.values,
        marker='o'
    )

    plt.title("Sales Trend Over Time (Monthly)")
    plt.xlabel("Date")
    plt.ylabel("Total Sales (in Thousands)")
    plt.grid(True)

    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()






def sales_by_region():
    # Aggregate sales by region
    data = df.groupby("Region")["Sales"].sum()

  
    data = data[data.index.isin(["CENTRAL", "EAST", "SOUTH", "WEST"])]

    plt.figure(figsize=(8, 8))

    
    def autopct_format(pct):
        return f"{pct:.1f}%" if pct >= 2 else ""

    wedges, texts, autotexts = plt.pie(
        data,
        autopct=autopct_format,
        startangle=90,
        pctdistance=1.12,
        labeldistance=1.25
    )

    plt.title("Sales Distribution by Region", fontsize=14)

   
    plt.legend(
        wedges,
        data.index,
        title="Region",
        loc="center left",
        bbox_to_anchor=(1.05, 0.5)
    )

    plt.tight_layout()
    plt.show()

import textwrap

def top_products_by_sales():
    data = (
        df.groupby("Product Name")["Sales"]
        .sum()
        .sort_values(ascending=True)
        .tail(10)
    )

    # Normalize as % of highest selling product
    sales_percent = (data / data.max()) * 100

    products = sales_percent.index.astype(str).tolist()
    values = sales_percent.values.tolist()

    plt.figure(figsize=(10, 6))
    bars = plt.barh(products, values)

    plt.title("Top 10 Selling Products by Sales (Relative Comparison)")
    plt.xlabel("Sales (% of Top Product)")
    plt.ylabel("Product Name")

    # Value labels
    for bar, val in zip(bars, values):
        plt.text(
            val + 1,
            bar.get_y() + bar.get_height() / 2,
            f"{val:.1f}%",
            va="center",
            fontsize=9
        )

    plt.tight_layout()
    plt.show()



# =====================================
# MENU-DRIVEN PROGRAM
# =====================================

while True:
    print("\n--- PART 3: VISUALIZATION MENU ---")
    print("1. Bar Chart: Total Sales by State")
    print("2. Bar Chart: Total Sales by Category")
    print("3. Line Chart: Sales Trend Over Time")
    print("4. Pie Chart: Sales Distribution by Region")
    print("5. Bar Chart: Top N Selling Products by Sales")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        sales_by_state()
    elif choice == "2":
        sales_by_category()
    elif choice == "3":
        sales_trend_over_time()
    elif choice == "4":
        sales_by_region()
    elif choice == "5":
        top_products_by_sales()
    elif choice == "6":
        print("Exiting visualization program.")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 6.")
