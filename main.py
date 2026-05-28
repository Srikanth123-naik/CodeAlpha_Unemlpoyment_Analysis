# ==========================================
# UNEMPLOYMENT ANALYSIS WITH PYTHON
# ==========================================

# Import Libraries
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# LOAD DATASET
# ==========================================

df = pd.read_csv("Unemployment_Rate_upto_11_2020.csv")

# Display First 5 Rows
print("\nFirst 5 Rows:\n")
print(df.head())

# Dataset Information
print("\nDataset Information:\n")
print(df.info())

# Check Missing Values
print("\nMissing Values:\n")
print(df.isnull().sum())

# ==========================================
# CLEAN COLUMN NAMES
# ==========================================

df.columns = df.columns.str.strip()

# ==========================================
# CONVERT DATE COLUMN
# ==========================================

df['Date'] = pd.to_datetime(df['Date'])

# ==========================================
# AVERAGE UNEMPLOYMENT RATE
# ==========================================

avg_unemployment = df.groupby('Date')['Estimated Unemployment Rate (%)'].mean()

# ==========================================
# PLOT GRAPH
# ==========================================

plt.figure(figsize=(12,6))

plt.plot(
    avg_unemployment.index,
    avg_unemployment.values,
    marker='o'
)

plt.xlabel("Date")

plt.ylabel("Average Unemployment Rate (%)")

plt.title("Average Unemployment Rate Over Time")

plt.xticks(rotation=45)

plt.grid(True)

plt.show()

# ==========================================
# INSIGHTS
# ==========================================

highest_rate = avg_unemployment.max()

lowest_rate = avg_unemployment.min()

print("\n========== INSIGHTS ==========\n")

print("Highest Average Unemployment Rate:")
print(highest_rate)

print("\nLowest Average Unemployment Rate:")
print(lowest_rate)

print("\nConclusion:")
print("Unemployment increased significantly during the Covid-19 period.")