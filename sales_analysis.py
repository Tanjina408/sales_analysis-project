import pandas as pd
import matplotlib.pyplot as plt

# Read the sales dataset
data = pd.read_csv("sales_data.csv")

# Display the dataset
print(data)

# Calculate revenue
data["Revenue"] = data["Quantity"] * data["Price"]

# Calculate total revenue
total_revenue = data["Revenue"].sum()
print("\nRevenue calculated:")
product_revenue=data.groupby("Product")["Revenue"].sum()
print(product_revenue)
print("total revenue = ", total_revenue)



# make a pie chart
plt.figure(figsize=(8, 8))

plt.pie(
    product_revenue,
    labels=product_revenue.index,
    autopct='%1.1f%%',
    startangle=90
)

plt.title("Revenue Contribution by Product")

plt.show()

