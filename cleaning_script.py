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

# -----------------------------
# 3. Standardize Text Values
# -----------------------------
df['type'] = df['type'].str.strip().str.title()           # e.g., "movie", "tv show"
df['country'] = df['country'].str.strip().str.title()     # standardize country names
df['title'] = df['title'].str.strip()
# -----------------------------
# 4. Convert Date Formats
# -----------------------------
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')  # Convert to datetime
# Optional: Format for output
df['date_added_formatted'] = df['date_added'].dt.strftime('%d-%m-%Y')

# -----------------------------
# 5. Rename Column Headers
# -----------------------------
df.columns = df.columns.str.lower().str.replace(' ', '_')
# -----------------------------
# 6. Check and Fix Data Types
# -----------------------------
print("\nData types:")
print(df.dtypes)

# Ensure correct types
df['release_year'] = pd.to_numeric(df['release_year'], errors='coerce')
# Now df['release_year'] will be numeric (int or float)
# df['date_added'] is already datetime

# -----------------------------
# Save the Cleaned Data
# -----------------------------
df.to_csv('netflix_cleaned.csv', index=False)
print("\n✅ Data cleaned and saved to 'netflix_cleaned.csv'")

