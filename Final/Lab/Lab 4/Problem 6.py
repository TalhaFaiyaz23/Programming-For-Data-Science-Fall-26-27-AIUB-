# Create a pie chart to represent the proportion of passengers who survived and did not survive. Label the categories and display their percentages.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = sns.load_dataset('titanic')

# Count survival outcomes (0 = Did Not Survive, 1 = Survived)
survival_counts = df['survived'].value_counts()
labels = ['Did Not Survive', 'Survived']

plt.figure(figsize=(7, 7))
plt.pie(
    survival_counts.values, 
    labels=labels, 
    autopct='%1.1f%%', 
    startangle=90, 
    colors=['lightcoral', 'lightgreen']
)

plt.title('Proportion of Passengers Who Survived vs. Did Not Survive')
plt.show()

# Code Explanation: 
# value_counts() sorts counts in descending order by default (so 0 comes first, followed by 1). autopct='%1.1f%%' formats and displays percentages directly on the slices, and startangle=90 rotates the chart for cleaner alignment.

# Interpretation: 
# Roughly 61.6% of passengers on board perished, while only 38.4% survived.