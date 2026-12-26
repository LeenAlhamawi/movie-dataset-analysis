import pandas as pd
import numpy as np
from pathlib import Path

# Get the project directory
BASE_DIR = Path(__file__).resolve().parent

# Load dataset
df = pd.read_csv(BASE_DIR / "data" / "movies.csv")
print(df.columns) 

# Display first 5 rows
print("First 5 rows:")
print(df.head())

# Display dataset shape
print("\nDataset shape:")
print(df.shape)

# Display data types
print("\nData types:")
print(df.dtypes)

# Check missing values
print("\nMissing values:")
print(df.isna().sum())

# Handle missing values

# Fill missing text values with "Unknown"
text_columns = ["genres", "homepage", "keywords", "overview",
                "spoken_languages", "tagline", "cast", "director"]

for col in text_columns:
    df[col] = df[col].fillna("Unknown")

# Fill missing numerical values with median
df["runtime"] = df["runtime"].fillna(df["runtime"].median())

# Drop the row with missing release_date
df = df.dropna(subset=["release_date"])

# Check missing values after handling
print("\nMissing values after handling:")
print(df.isna().sum())

# Select rows and columns using loc
print("\nUsing loc:")
print(df.loc[0:4, ["title", "budget", "revenue"]])

# Select rows and columns using iloc
print("\nUsing iloc:")
print(df.iloc[0:5, 0:5])

# Filter movies using two conditions
filtered_movies = df[
    (df["budget"] > 10000000) &
    (df["vote_average"] > 7)
]

print("\nMovies with budget > 10 million and rating > 7:")
print(filtered_movies[["title", "budget", "vote_average"]].head(10))

# Create a new column for movie profit
df["profit"] = df["revenue"] - df["budget"]

print("\nMovies with calculated profit:")
print(df[["title", "budget", "revenue", "profit"]].head())

# Sort movies by revenue in descending order
top_movies = df.sort_values(by="revenue", ascending=False)

# Display top 5 movies
print("\nTop 5 movies by revenue:")
print(top_movies[["title", "revenue"]].head(5))

# Group movies by director and calculate statistics
director_stats = df.groupby("director").agg(
    average_revenue=("revenue", "mean"),
    total_movies=("title", "count")
)

# Sort directors by average revenue
director_stats = director_stats.sort_values(
    by="average_revenue", ascending=False
)

# Create results folder if it does not exist
results_dir = BASE_DIR / "results"
results_dir.mkdir(exist_ok=True)

# Save summary to CSV
director_stats.to_csv(results_dir / "summary.csv")

print("\nDirector statistics saved to results/summary.csv")

# Convert popularity column to NumPy array
popularity_array = df["popularity"].to_numpy()

# Calculate statistical values using NumPy
print("\nNumPy calculations:")
print("Mean:", np.mean(popularity_array))
print("Standard Deviation:", np.std(popularity_array))
print("Maximum:", np.max(popularity_array))

# Find the index of the maximum popularity value
max_index = np.argmax(popularity_array)

print("\nMovie with maximum popularity:")
print("Index:", max_index)
print("Movie:", df.iloc[max_index]["title"])
print("Popularity:", popularity_array[max_index])

# Classify movies based on popularity
df["popularity_level"] = np.where(
    df["popularity"] >= 50,
    "High",
    "Low"
)

print("\nPopularity classification:")
print(df[["title", "popularity", "popularity_level"]].head(10))

# Normalize popularity using broadcasting
popularity_normalized = (
    popularity_array - popularity_array.mean()
) / popularity_array.std()

print("\nNormalized popularity:")
print(popularity_normalized[:5])

# Compare Pandas and NumPy standard deviation
pandas_std = df["popularity"].std()
numpy_std = np.std(popularity_array)

print("\nStandard deviation comparison:")
print("Pandas standard deviation:", pandas_std)
print("NumPy standard deviation:", numpy_std)
# Pandas uses ddof=1 by default (sample standard deviation),
# while NumPy uses ddof=0 by default (population standard deviation).

# Calculate Z-score using NumPy
df["popularity_zscore"] = (
    popularity_array - np.mean(popularity_array)
) / np.std(popularity_array)

# Display first 5 rows
print("\nPopularity Z-score:")
print(df[["title", "popularity_zscore"]].head())
