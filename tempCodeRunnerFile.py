import pandas as pd

# Load your dataset
df = pd.read_csv('Netflix_movies_and_tv_shows_clustering.csv')

# -----------------------------
# 1. Identify and Handle Missing Values
# -----------------------------
print("Missing values per column:")
print(df.isnull().sum())  # Show nulls

# Fill or drop as needed
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Unknown')
df['rating'] = df['rating'].fillna('Not Rated')
df = df.dropna(subset=['type', 'title'])  # Drop rows missing critical values

# -----------------------------
# 2. Remove Duplicates
# -----------------------------
duplicates = df.duplicated().sum()
print(f"\nDuplicate rows: {duplicates}")

df = df.drop_duplicates()