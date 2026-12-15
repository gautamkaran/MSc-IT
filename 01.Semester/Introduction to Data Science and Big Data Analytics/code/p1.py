# Aim: To perform data cleaning and preprocessing on a raw sales dataset by handling missing values, removing duplicates, detecting, and treating outliers using the IQR method, and normalizing numerical attributes.

import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# 1. Create Dataset
data = {
    "Product": ["A", "B", "C", "D", "D"],
    "Sales": [100, 200, None, 400, 400],
    "Profit": [10, 20, 30, 1000, 1000],
}

df = pd.DataFrame(data)


print("Original Dataset:")
print(df)
# df.head() # first 5 rows
# df.tail() # last 5 rows
# df.shape[0] # number of rows
# df.shape[1] # number of columns

# 2. Handle Missing Values
df = df.fillna(df.median(numeric_only=True))

# 3. Remove Duplicates
df = df.drop_duplicates()

# 4. Detect and Remove Outliers
for col in ["Sales", "Profit"]:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    df = df[(df[col] >= lower) & (df[col] <= upper)]

# 5. Normalize Numerical Columns
scaler = MinMaxScaler()
df[["Sales", "Profit"]] = scaler.fit_transform(df[["Sales", "Profit"]])

# 6. Final Dataset
print("\nFinal Dataset:")
print(df)
