import pandas as pd
df = pd.read_csv("movies.csv")

for column in df.columns:
    if df[column].isnull().any():

        if pd.api.types.is_numeric_dtype(df[column]):
            value = df[column].median()
            if pd.isna(value):
                value = 0
            df[column] = df[column].fillna(value)

        else:
            mode = df[column].mode()
            if not mode.empty:
                value = mode.iloc[0]
            else:
                value = "Unknown"
            df[column] = df[column].fillna(value)

df.to_csv("missing_filled.csv",index=False)

print("Missing values handled successfully!")
print("Processed dataset saved.")