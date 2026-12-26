# Movie Dataset Analysis

## Dataset

- **Name:** TMDB 5000 Movie Dataset
- **Source:** [Kaggle - TMDB 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)
- **Rows:** 4,803
- **Columns:** 24
- **File:** `data/movies.csv`

## Project Description

This project uses Python, Pandas, and NumPy to explore and analyze movie data.

## How to Run

1. Install Python.
2. Install the required libraries:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the analysis:

   ```bash
   python analysis.py
   ```

## Analysis

- Loading and exploring the dataset.
- Checking and handling missing values.
- Selecting and filtering data using Pandas.
- Creating a profit column.
- Sorting and grouping movie data.
- Calculating statistical measures using NumPy.
- Normalizing popularity values.

## Findings

- The dataset contains 4,803 movies and 24 columns.
- Several columns contain missing values, especially `homepage` and `tagline`.
- A new `profit` column was created by subtracting budget from revenue.
- NumPy was used to calculate popularity statistics and identify the movie with the highest popularity.

## Limitation

The dataset contains missing information. Filling missing values with "Unknown" or the median may affect some analysis results.


## Results

- Grouped movies by director and calculated average revenue and total movies.
- Saved the director statistics in `results/summary.csv`.
- Added a NumPy Z-score column to measure how each movie's popularity differs from the average popularity.

- The summary includes results for each director, sorted by average revenue.
This project uses Python, Pandas, and NumPy for data analysis.
This project demonstrates data analysis using Pandas and NumPy.
## How to Run

1. Install Python.
2. Install the required libraries:

   ```bash
   pip install pandas numpy

## Limitations

- The analysis is based on one movie dataset.
- Missing values were handled using simple methods such as median imputation and filling text values with "Unknown".
- The results depend on the quality and completeness of the dataset.