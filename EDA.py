import pandas as pd

# Load data
d1 = pd.read_csv("Diabetes 22.csv")

# Columns where zero is invalid
cols_with_zero_issue = ['Glucose','BloodPressure','SkinThickness','Insulin','BMI']

# Replace zeros with column-wise mean (excluding zeros)
for col in cols_with_zero_issue:
    mean_val = d1.loc[d1[col] != 0, col].mean()
    d1[col] = d1[col].replace(0, mean_val)

# Save cleaned data
d1.to_csv("Diabetes_cleaned_data_N.csv", index=False)

print("Data cleaned successfully")