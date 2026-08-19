import pandas as pd

file_path = "data/raw/INvideos copy.csv"

df = pd.read_csv(file_path)

print("First 5 rows:")
print(df.head())

print("\nNumber of rows and columns:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nNumerical statistics:")
print(df[["views", "likes", "dislikes", "comment_count"]].describe())

print("\nDuplicate rows:")
print(df.duplicated().sum())

print("\nMissing values:")
print(df.isnull().sum())