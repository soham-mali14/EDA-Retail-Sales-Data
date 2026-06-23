import pandas as pd
import matplotlib.pyplot as plt

# Load CSV
df = pd.read_csv('retail_sales.csv')

# Display data
print(df)

# Average Sales
avg_sales = df['Sales'].mean()
print("Average Sales =", avg_sales)

# Bar Chart
plt.bar(df['Product'], df['Sales'])
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()

# Scatter Plot
plt.scatter(df['Advertising'], df['Sales'])
plt.title("Advertising vs Sales")
plt.xlabel("Advertising")
plt.ylabel("Sales")
plt.show()

# Heatmap
corr = df[['Sales', 'Profit', 'Advertising']].corr()

plt.imshow(corr, cmap='coolwarm')
plt.colorbar()
plt.xticks(range(len(corr.columns)), corr.columns)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title("Correlation Heatmap")
plt.show()