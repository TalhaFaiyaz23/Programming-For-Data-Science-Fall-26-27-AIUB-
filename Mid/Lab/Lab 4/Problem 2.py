# Create a line plot to visualize the average fare paid by passengers across different passenger classes. Include an appropriate title and axis labels.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = sns.load_dataset('titanic')


# Group by passenger class and calculate the mean fare

avg_fare_by_class = df.groupby('pclass')['fare'].mean()

plt.figure(figsize=(8, 5))
plt.plot(avg_fare_by_class.index, avg_fare_by_class.values, marker='o', linestyle='-', color='b', linewidth=2)

plt.title('Average Fare Paid by Passenger Class')
plt.xlabel('Passenger Class (1 = 1st, 2 = 2nd, 3 = 3rd)')
plt.ylabel('Average Fare ($)')
plt.xticks([1, 2, 3])  # Ensure x-axis only shows whole class numbers
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()


# Code Explanation: 
# groupby('pclass')['fare'].mean() computes the average ticket price per class. plt.plot() connects these averages, while marker='o' highlights the exact data points. plt.xticks([1, 2, 3]) prevents decimal ticks (like 1.5) on the x-axis.

# Interpretation: 
# There is a steep downward trend in average fare from 1st class (~$84) to 2nd class (~$21) and 3rd class (~$14), reflecting luxury accommodations in 1st class.