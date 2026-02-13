import pandas as pd
import matplotlib.pyplot as plt

# ===== Step 1: Load Dataset =====
df = pd.read_csv("restaurants.csv")

# ===== Step 2: Count Restaurants in Each Price Range =====
price_counts = df['Price range'].value_counts().sort_index()

print("===== Price Range Distribution =====")
print(price_counts)

# ===== Step 3: Calculate Percentages =====
total_restaurants = len(df)
price_percentages = (price_counts / total_restaurants) * 100

print("\n===== Percentage of Restaurants in Each Price Range =====")
for pr, percent in price_percentages.items():
    print(f"Price Range {pr}: {percent:.2f}%")

# ===== Step 4: Create Bar Chart =====
plt.figure()
plt.bar(price_counts.index, price_counts.values)
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")
plt.title("Distribution of Price Ranges among Restaurants")
plt.show()

# ===== Step 5: Save Percentage Results =====
result = pd.DataFrame({
    "Price Range": price_counts.index,
    "Restaurant Count": price_counts.values,
    "Percentage (%)": price_percentages.values
})

result.to_csv("price_range_distribution.csv", index=False)

print("\nResults saved as 'price_range_distribution.csv'")
