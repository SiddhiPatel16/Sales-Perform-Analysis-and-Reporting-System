import pandas as pd
import sqlite3


# STEP 1: LOAD CSV FILES USING PANDAS


orders_df = pd.read_csv("Orders.csv", encoding="latin1")
returns_df = pd.read_csv("Returns.csv", encoding="latin1")
people_df = pd.read_csv("People.csv", encoding="latin1")

print("Step 1 completed: CSV files loaded")


# STEP 2: CREATE SQLITE DATABASE

conn = sqlite3.connect("superstore.db")
cursor = conn.cursor()

print("Step 2 completed: SQL database created")


# STEP 3: LOAD DATA INTO SQL TABLES

orders_df.to_sql("Orders", conn, if_exists="replace", index=False)
returns_df.to_sql("Returns", conn, if_exists="replace", index=False)
people_df.to_sql("People", conn, if_exists="replace", index=False)

print("Step 3 completed: Data loaded into SQL tables")


# STEP 4: CLEAN DATA USING SQL

cursor.execute("""
UPDATE Orders
SET
    City = UPPER(TRIM(City)),
    State = UPPER(TRIM(State)),
    Category = UPPER(TRIM(Category)),
    "Sub-Category" = UPPER(TRIM("Sub-Category")),
    "Ship Mode" = UPPER(TRIM("Ship Mode")),
    Region = UPPER(TRIM(Region));
""")
conn.commit()

print("Step 4 completed: Text data standardized")


# STEP 5: REMOVE DUPLICATES

cursor.execute("""
DELETE FROM Orders
WHERE rowid NOT IN (
    SELECT MIN(rowid)
    FROM Orders
    GROUP BY "Order ID", "Product ID", Quantity
);
""")
conn.commit()

print("Step 5 completed: Duplicate rows removed")


# STEP 6: JOIN ORDERS & RETURNS

cursor.execute("DROP TABLE IF EXISTS Orders_Returns;")

cursor.execute("""
CREATE TABLE Orders_Returns AS
SELECT
    o.*,
    CASE
        WHEN r.Returned = 'Yes' THEN 1
        ELSE 0
    END AS IsReturned
FROM Orders o
LEFT JOIN Returns r
ON o."Order ID" = r."Order ID";
""")
conn.commit()

print("Step 6 completed: Orders and Returns joined")





# STEP 7: JOIN WITH PEOPLE TABLE

cursor.execute("DROP TABLE IF EXISTS Final_Orders;")

cursor.execute("""
CREATE TABLE Final_Orders AS
SELECT
    orr.*,
    p.Person
FROM Orders_Returns orr
LEFT JOIN People p
ON orr.Region = p.Region;
""")
conn.commit()

print("Step 7 completed: People table joined")


# STEP 8: CREATE DERIVED COLUMNS

cursor.execute("ALTER TABLE Final_Orders ADD COLUMN OrderYear INTEGER;")
cursor.execute("ALTER TABLE Final_Orders ADD COLUMN ProfitMargin REAL;")

cursor.execute("""
UPDATE Final_Orders
SET
    OrderYear = strftime('%Y', "Order Date"),
    ProfitMargin = CASE
        WHEN Sales = 0 THEN 0
        ELSE Profit / Sales
    END;
""")
conn.commit()

print("Step 8 completed: Derived columns created")

# STEP 9: SAVE CLEANED DATA AS CSV

final_df = pd.read_sql("SELECT * FROM Final_Orders", conn)
final_df.to_csv("Final_Orders_Cleaned.csv", index=False)

print("Step 9 completed: Cleaned data saved as CSV")


# FINISH

conn.close()

