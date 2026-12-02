# Create a bar chart to compare the number of male and female passengers in the Titanic dataset. Include an appropriate title and axis labels.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = sns.load_dataset('titanic')

# Count the occurrences of each gender

gender_counts = df['sex'].value_counts()

plt.figure(figsize=(7, 5))
plt.bar(gender_counts.index, gender_counts.values, color=['steelblue', 'salmon'], width=0.5)

plt.title('Number of Male vs. Female Passengers')
plt.xlabel('Gender')
plt.ylabel('Number of Passengers')
plt.show()

# Code Explanation: 
# value_counts() tallies the total number of rows for 'male' and 'female'. plt.bar() draws vertical bars where .index provides category names and .values provides the counts.

# Interpretation: 
# Male passengers significantly outnumbered female passengers on the Titanic (577 males vs. 314 females).