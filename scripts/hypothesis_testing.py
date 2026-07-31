import pandas as pd
from scipy.stats import ttest_ind

# Load the dataset
df = pd.read_csv("../dataset/Cleaned_Sales_Dataset.csv")

# Display first few rows
print("First 5 rows:")
print(df.head())

# Separate sales by gender
male_sales = df[df["Gender"] == "Male"]["Total_Sales"]
female_sales = df[df["Gender"] == "Female"]["Total_Sales"]

# Perform Independent T-Test
t_stat, p_value = ttest_ind(male_sales, female_sales)

print("\nHypothesis Testing Results")
print("---------------------------")
print(f"T-Statistic : {t_stat:.4f}")
print(f"P-Value     : {p_value:.4f}")

# Decision
alpha = 0.05

if p_value < alpha:
    print("\nResult: Reject the Null Hypothesis")
    print("There is a statistically significant difference in sales between Male and Female customers.")
else:
    print("\nResult: Fail to Reject the Null Hypothesis")
    print("There is no statistically significant difference in sales between Male and Female customers.")