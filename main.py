import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("visualizations", exist_ok=True)

df = pd.read_csv("sales_data.csv")

print("=" * 50)
print("SALES DATA ANALYSIS")
print("=" * 50)

print("Dataset Shape:", df.shape)
print("Columns:", df.columns.tolist())
print(df.head())
print(df.isnull().sum())
print(df.describe())

numeric_columns = df.select_dtypes(include="number").columns

if len(numeric_columns) == 0:
    print("No numeric columns found.")
    exit()

column = numeric_columns[0]

plt.figure(figsize=(8,5))
df[column].value_counts().head(10).plot(kind="bar")
plt.tight_layout()
plt.savefig("visualizations/bar_chart.png")
plt.close()

plt.figure(figsize=(8,5))
df[column].head(20).plot(kind="line", marker="o")
plt.tight_layout()
plt.savefig("visualizations/line_chart.png")
plt.close()

plt.figure(figsize=(6,6))
df[column].value_counts().head(5).plot(kind="pie", autopct="%1.1f%%")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/pie_chart.png")
plt.close()

print("Analysis completed successfully.")
