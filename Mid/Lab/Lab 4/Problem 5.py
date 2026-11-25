# Create a histogram to visualize the distribution of passenger ages. Use an appropriate number of bins and add a title and axis labels.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = sns.load_dataset('titanic')

plt.figure(figsize=(8, 5))

# dropna() removes missing age values so matplotlib doesn't throw warnings

plt.hist(df['age'].dropna(), bins=20, color='skyblue', edgecolor='black')

plt.title('Distribution of Passenger Ages')
plt.xlabel('Age (Years)')
plt.ylabel('Frequency (Number of Passengers)')
plt.grid(axis='y', linestyle='--', alpha=0.6)
plt.show()

# Code Explanation: 
# plt.hist() groups continuous age values into 20 equal-width intervals (bins=20), showing how many passengers fall into each age bracket. .dropna() safely excludes missing age records.

# Interpretation: 
# The age distribution is slightly right-skewed. Most passengers were young adults between 20 and 35 years old, with a smaller peak for infants/young children (ages 0–5).