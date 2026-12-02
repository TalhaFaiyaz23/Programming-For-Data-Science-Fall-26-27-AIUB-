# Problem 1 : Load the Titanic dataset using Pandas. Display the first five rows and inspect the dataset. Identify the numerical and categorical attributes that can be used for visualization.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns  # Used only to load the Titanic dataset

# Load the Titanic dataset 

df = sns.load_dataset('titanic')

# Display the first five rows

print("First 5 rows:")
print(df.head())

# Inspect dataset structure, data types, and missing values

print("\nDataset Info:")
df.info()

# df.head() previews the first 5 records to verify columns loaded properly.

# df.info() reveals column names, non-null counts (highlighting missing values in age, embarked, and deck), and data types (int64, float64, object, category, bool).

# Numerical Attributes (for histograms, scatter plots, line aggregations): age, fare, sibsp (siblings/spouses aboard), parch (parents/children aboard).

# Categorical Attributes (for bar charts, pie charts, grouping): survived (0 = No, 1 = Yes), pclass (1st, 2nd, 3rd class), sex (male, female), embarked (port of embarkation), who (man, woman, child).