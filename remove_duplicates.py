import pandas as pd

df = pd.read_csv("missing_filled.csv")

before = len(df)

df = df.drop_duplicates(keep="first")

after = len(df)

df.to_csv("final_dataset.csv", index=False)

print("Duplicate rows removed successfully!")
print("Rows before removal:", before)
print("Rows after removal:", after)
print("Duplicates removed:", before - after)