# Create a scatter plot to visualize the relationship between passenger age and fare. Add an appropriate title and axis labels.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = sns.load_dataset('titanic')


plt.figure(figsize=(8, 5))
plt.scatter(df['age'], df['fare'], alpha=0.5, color='teal', edgecolors='k')

plt.title('Relationship Between Passenger Age and Fare')
plt.xlabel('Age (Years)')
plt.ylabel('Fare ($)')
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()


# Code Explanation: 
# plt.scatter() plots individual passengers as points using age on the x-axis and fare on the y-axis. alpha=0.5 makes overlapping points semi-transparent so dense clusters are visible.

# Interpretation: 
# There is no strong linear correlation between age and fare—passengers across all age groups mostly paid under $100, with a few high-fare outliers (up to ~$512) scattered among adults.