# Create a figure containing two subplots:
# 1. A histogram showing the distribution of passenger ages.
# 2. A bar chart showing the number of passengers in each passenger class. Add appropriate titles to both subplots.


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset('titanic')

fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(14, 5))

# Subplot 1: Histogram of passenger ages

axes[0].hist(df['age'].dropna(), bins=20, color='mediumpurple', edgecolor='black')
axes[0].set_title('Distribution of Passenger Ages')
axes[0].set_xlabel('Age (Years)')
axes[0].set_ylabel('Frequency')

# Subplot 2: Bar chart of passengers per class

class_counts = df['pclass'].value_counts().sort_index()
axes[1].bar(class_counts.index.astype(str), class_counts.values, color='goldenrod', width=0.5)
axes[1].set_title('Number of Passengers by Class')
axes[1].set_xlabel('Passenger Class')
axes[1].set_ylabel('Number of Passengers')

plt.tight_layout()
plt.show()