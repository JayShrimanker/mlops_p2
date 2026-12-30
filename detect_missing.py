import pandas as pd
df = pd.read_csv("movies.csv")

print("Missing Values Detail")
missing = df.isnull().sum()

for column, count in missing.items():
    print(f"{column}: {count}")

print("\nTotal Missing Values:", missing.sum())