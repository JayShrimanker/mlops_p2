import pandas as pd

df = pd.read_csv("missing_filled.csv")

duplicates = df.duplicated()

print("Duplicate Rows Report")
print("---------------------")

print("Total Rows:", len(df))
print("Duplicate Rows:", duplicates.sum())

if duplicates.sum() > 0:
    print("\nDuplicate Records:")
    print(df[duplicates])
else:
    print("\nNo duplicate rows found.")