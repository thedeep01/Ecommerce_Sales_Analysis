import pandas as pd
import matplotlib.pyplot as plt
# Load our sales dataset
df = pd.read_csv("Dataset/kautilya-practice-sales.csv")

# Display first 5 records
print(df.head())
# Check total rows and columns
print("Dataset Shape:", df.shape)
# Display all column names
print("Column Names:")
print(df.columns)
# Check data types of all columns
print("Data Types:")
print(df.dtypes)
# Check missing values
print("Missing Values:")
print(df.isnull().sum())
# Display statistical summary
print("Sales Data Statistics:")
print(df.describe())
# Check duplicate records
print("Duplicate Records:")
print(df.duplicated().sum())
# Identify missing values
print("Missing Values:")
print(df.isnull().sum())
# Remove duplicate records
df = df.drop_duplicates()

# Check duplicates again
print("Duplicates after cleaning:")
print(df.duplicated().sum())
# Count missing values
print("Missing values before cleaning:")
print(df.isnull().sum())
# Final dataset verification
print("Final Dataset Information:")

print("Total Rows and Columns:", df.shape)

print("Total Duplicate Records:", df.duplicated().sum())

print("Total Missing Values:", df.isnull().sum().sum())
# Calculate total revenue
total_revenue = df["revenue"].sum()

print("Total Business Revenue:", total_revenue)
# Calculate total profit
total_profit = df["revenue"].sum() - df["cost"].sum()

print("Total Business Profit:", total_profit)
# Calculate revenue by city
city_revenue = df.groupby("city")["revenue"].sum()

print("Revenue by City:")
print(city_revenue)
# Find the city with highest revenue
highest_city = city_revenue.idxmax()

highest_revenue = city_revenue.max()

print("Highest Revenue City:", highest_city)
print("Highest Revenue:", highest_revenue)
# Calculate total units sold by product
product_sales = df.groupby("product")["units"].sum()

print("Total Units Sold by Product:")
print(product_sales)
# Find the best-selling product
best_product = product_sales.idxmax()

highest_units = product_sales.max()

print("Best-Selling Product:", best_product)
print("Total Units Sold:", highest_units)
# Calculate revenue by sales channel
channel_revenue = df.groupby("channel")["revenue"].sum()

print("Revenue by Sales Channel:")
print(channel_revenue)
# Find the highest-revenue sales channel
best_channel = channel_revenue.idxmax()

highest_channel_revenue = channel_revenue.max()

print("Best Sales Channel:", best_channel)
print("Highest Channel Revenue:", highest_channel_revenue)
# Business financial summary

total_revenue = df["revenue"].sum()
total_cost = df["cost"].sum()
total_profit = total_revenue - total_cost

print("===== BUSINESS FINANCIAL SUMMARY =====")
print("Total Revenue:", total_revenue)
print("Total Cost:", total_cost)
print("Total Profit:", total_profit)
# My First Sales Graph

city_revenue = df.groupby("city")["revenue"].sum()

plt.figure(figsize=(8, 5))

city_revenue.plot(kind="bar")

plt.title("Sales Revenue by City")
plt.xlabel("City")
plt.ylabel("Revenue")
plt.savefig("Visualization/sales_revenue_by_city.png")
plt.show()
# Revenue by Sales Channel - Pie Chart

channel_revenue = df.groupby("channel")["revenue"].sum()

plt.figure(figsize=(7, 7))

channel_revenue.plot(kind="pie", autopct="%1.1f%%")

plt.title("Revenue Share by Sales Channel")

plt.ylabel("")
plt.savefig("Visualization/revenue_by_channel.png")
plt.show()
# Monthly Sales Trend

df["order_date"] = pd.to_datetime(df["order_date"])

monthly_sales = df.groupby(
    df["order_date"].dt.to_period("M")
)["revenue"].sum()

plt.figure(figsize=(10, 5))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")

plt.grid(True)
plt.savefig("Visualization/monthly_sales_trend.png")
plt.show()
# Product Sales Chart

product_sales = df.groupby("product")["units"].sum()

plt.figure(figsize=(10, 5))

product_sales.plot(kind="bar")

plt.title("Total Units Sold by Product")
plt.xlabel("Product")
plt.ylabel("Units Sold")

plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Visualization/product_sales_chart.png")
plt.show()
# LESSON 20 - Advanced Sales Analysis

# Highest Revenue Month

monthly_revenue = df.groupby(
    df["order_date"].dt.to_period("M")
)["revenue"].sum()

best_month = monthly_revenue.idxmax()

highest_revenue = monthly_revenue.max()

print("===== BEST SALES MONTH =====")
print("Month:", best_month)
print("Highest Revenue:", highest_revenue)
# Best Revenue Generating Product

product_revenue = df.groupby("product")["revenue"].sum()

best_product = product_revenue.idxmax()

highest_product_revenue = product_revenue.max()

print("===== BEST REVENUE PRODUCT =====")
print("Product:", best_product)
print("Revenue:", highest_product_revenue)
# Most Profitable City

df["profit"] = df["revenue"] - df["cost"]

city_profit = df.groupby("city")["profit"].sum()

best_city = city_profit.idxmax()

highest_profit = city_profit.max()

print("===== MOST PROFITABLE CITY =====")
print("City:", best_city)
print("Total Profit:", highest_profit)
# Most Profitable Sales Channel

channel_profit = df.groupby("channel")["profit"].sum()

best_channel = channel_profit.idxmax()

highest_channel_profit = channel_profit.max()

print("===== MOST PROFITABLE CHANNEL =====")
print("Channel:", best_channel)
print("Total Profit:", highest_channel_profit)
# LESSON 21 - BUSINESS DASHBOARD

total_revenue = df["revenue"].sum()
total_cost = df["cost"].sum()
total_profit = total_revenue - total_cost

best_product = df.groupby("product")["revenue"].sum().idxmax()

best_city = df.groupby("city")["profit"].sum().idxmax()

best_channel = df.groupby("channel")["profit"].sum().idxmax()

print("\n")
print("===================================")
print("       BUSINESS DASHBOARD")
print("===================================")

print("Total Revenue:", total_revenue)
print("Total Cost:", total_cost)
print("Total Profit:", total_profit)

print("-----------------------------------")

print("Best Product:", best_product)
print("Most Profitable City:", best_city)
print("Most Profitable Channel:", best_channel)

print("===================================")
# LESSON 21 - VISUAL BUSINESS DASHBOARD

total_revenue = df["revenue"].sum()
total_cost = df["cost"].sum()
total_profit = total_revenue - total_cost

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# Revenue Chart
axes[0, 0].bar(["Revenue"], [total_revenue])
axes[0, 0].set_title("Total Revenue")

# Cost Chart
axes[0, 1].bar(["Cost"], [total_cost])
axes[0, 1].set_title("Total Cost")

# Profit Chart
axes[1, 0].bar(["Profit"], [total_profit])
axes[1, 0].set_title("Total Profit")

# Business Summary
axes[1, 1].axis("off")
axes[1, 1].text(
    0.1, 0.7,
    f"Revenue: Rs. {total_revenue:,.2f}\n\n"
    f"Cost: Rs. {total_cost:,.2f}\n\n"
    f"Profit: Rs. {total_profit:,.2f}",
    fontsize=13
)

plt.suptitle("ECOMMERCE BUSINESS DASHBOARD", fontsize=16)

plt.tight_layout()

plt.savefig("Visualization/business_dashboard.png")

plt.show()
# LESSON 22 - PROFESSIONAL BUSINESS DASHBOARD

df["profit"] = df["revenue"] - df["cost"]

fig, axes = plt.subplots(2, 2, figsize=(14, 9))

fig.suptitle(
    "ECOMMERCE SALES PERFORMANCE DASHBOARD",
    fontsize=17,
    fontweight="bold"
)

# 1. Revenue by City
city_revenue = df.groupby("city")["revenue"].sum()
city_revenue.plot(kind="bar", ax=axes[0, 0])
axes[0, 0].set_title("Revenue by City")

# 2. Profit by City
city_profit = df.groupby("city")["profit"].sum()
city_profit.plot(kind="bar", ax=axes[0, 1])
axes[0, 1].set_title("Profit by City")

# 3. Top 5 Products
product_revenue = df.groupby("product")["revenue"].sum()
product_revenue.nlargest(5).plot(kind="bar", ax=axes[1, 0])
axes[1, 0].set_title("Top 5 Products by Revenue")

# 4. Profit by Channel
channel_profit = df.groupby("channel")["profit"].sum()
channel_profit.plot(kind="bar", ax=axes[1, 1])
axes[1, 1].set_title("Profit by Sales Channel")

plt.tight_layout()

plt.savefig("Visualization/professional_business_dashboard.png", dpi=300)

plt.show()
# LESSON 23 - PRODUCTS LOSING MONEY

df["profit"] = df["revenue"] - df["cost"]

product_profit = df.groupby("product")["profit"].sum()

loss_products = product_profit[product_profit < 0]

print("\n===== PRODUCTS LOSING MONEY =====")

if len(loss_products) > 0:
    print(loss_products)
else:
    print("No products are losing money!")
  # LOWEST PROFIT CITY

city_profit = df.groupby("city")["profit"].sum()

lowest_city = city_profit.idxmin()

lowest_profit = city_profit.min()

print("\n===== LOWEST PROFIT CITY =====")
print("City:", lowest_city)
print("Total Profit:", lowest_profit)
  # TOP 5 MOST PROFITABLE PRODUCTS

product_profit = df.groupby("product")["profit"].sum()

top_products = product_profit.nlargest(5)

print("\n===== TOP 5 PROFITABLE PRODUCTS =====")
print(top_products)
# TOP 5 LEAST PROFITABLE PRODUCTS

product_profit = df.groupby("product")["profit"].sum()

lowest_products = product_profit.nsmallest(5)

print("\n===== TOP 5 LEAST PROFITABLE PRODUCTS =====")
print(lowest_products)
# LESSON 24 - SALES PERFORMANCE RECOMMENDATIONS

product_profit = df.groupby("product")["profit"].sum()

average_profit = product_profit.mean()

print("\n===== PRODUCT PERFORMANCE REPORT =====")

for product, profit in product_profit.items():

    if profit >= average_profit:
        print(product, "- TOP PERFORMER ⭐")

    else:
        print(product, "- NEEDS ATTENTION ⚠️")
        