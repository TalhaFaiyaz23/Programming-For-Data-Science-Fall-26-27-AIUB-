# Create a figure containing three subplots to visualize:
# 1. The number of passengers by gender using a bar chart.
# 2. The distribution of passenger fares using a histogram.
# 3. The survival proportion using a pie chart.
# Ensure that each subplot has an appropriate title and that the figure is clearly organized.


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset('titanic')

fig, axes = plt.subplots(nrows=1, ncols=3, figsize=(18, 5))

# Subplot 1: Bar chart of passengers by gender

gender_counts = df['sex'].value_counts()
axes[0].bar(gender_counts.index, gender_counts.values, color=['steelblue', 'salmon'], width=0.5)
axes[0].set_title('Passengers by Gender')
axes[0].set_xlabel('Gender')
axes[0].set_ylabel('Count')

# Subplot 2: Histogram of passenger fares

axes[1].hist(df['fare'].dropna(), bins=25, color='mediumseagreen', edgecolor='black')
axes[1].set_title('Distribution of Passenger Fares')
axes[1].set_xlabel('Fare ($)')
axes[1].set_ylabel('Frequency')

# Subplot 3: Pie chart of survival proportion

survival_counts = df['survived'].value_counts()
axes[2].pie(
    survival_counts.values, 
    labels=['Did Not Survive', 'Survived'], 
    autopct='%1.1f%%', 
    startangle=90, 
    colors=['lightcoral', 'lightgreen']
)
axes[2].set_title('Survival Proportion')

plt.tight_layout()
plt.show()

# Code Explanation: 
# plt.subplots(1, 3, figsize=(18, 5)) creates a wide canvas holding three side-by-side plots indexed axes[0], axes[1], and axes[2]. Each subplot independently renders its respective chart type and title before plt.tight_layout() adjusts the spacing.

# Interpretation: 
# Together, the dashboard summarizes the ship's demographics and economics: a predominantly male passenger list (left), heavily right-skewed ticket prices concentrated below $50 (center), and an overall mortality rate exceeding 60% (right).