import pandas as pd

df = pd.read_csv("Program_Activities/titanic.csv")

"""
Programming Activity 1: Matplot Lib
 - Group the titanic dataset by "Pclass" and compute the total number of survivors ("Survived" sum) and the average fare paid ("Fare" mean)
 - Create a 1 x 2 subplot grit using the function plt.subplots()
- On the left subplot, make a vertical bar chart showing total survivors by "Pclass"
- on the right subplot, plot a horizontal bar chart showing average fare by "Pclass"
- Add appropriate titles, axis labels, and use plt.tight_layout() to prevent overlap
"""

import matplotlib.pyplot as plt

pclass = df.groupby("Pclass")
surv_by_class = pclass["Survived"].sum()
avg_fare_by_class = pclass["Fare"].mean()

fig, (plt1, plt2) = plt.subplots(1, 2)

plt1.bar(surv_by_class.index.astype(str), surv_by_class.values)
plt1.set_title("Total Survivors by Passenger Class")
plt1.set_xlabel("Passenger Class")
plt1.set_ylabel("Total Survivors")

plt2.barh(avg_fare_by_class.index.astype(str), avg_fare_by_class.values)
plt2.set_title("Avg Fare by Passenger Class")
plt2.set_xlabel("Passenger Class")
plt2.set_ylabel("Avg. Fare")

plt.tight_layout()
plt.show()

"""
Programming Activity 2: Seaborn
 - Set the Seaborn theme to "whitegrid"
 - Create a split violin plot (sns.violinplot) and compare the "Age" distribution across each "Pclass"
 - Split the violins by "Survived" status to compare survivors vs. non survivors 
 - Set clear plot tiles and axis labels
"""



"""
Programming Activity 3: Plotly
 - Create a new column "FamilySize" calculated as SibSp + Parch + 1 (plus one to account for the passenger themselves)
 - Build an interactive scatter plot (px.scatter) with "Age" on the x-axis and "Fare" on the y-axis
- Color the points by "Pclass", assign different point shapes by "Survived", and scale the marker sizes by "FamilySize"
- Customize the hover tooltip so hovering over a point displays the passenger's Name, Embarked port, and Sex
"""



"""
Programming Activity 4: Plotnine
 - Using plotnine, initialize a ggplot object with df, setting "Age" to "x" and "Fare" to "y". Color the points by factor(Survived) to treat survival status as a discrete category
 - Add a scatter point layer (geom_point) with a transparency (alpha) of 0.6 to reveal overlapping data points
 - Overlay a linear regression trendline layer using stat_smooth(method="lm"), setting se=False to hide the confidence interval ribbon
- Split the plot into separate panels by embark port (Embarked) using facet_wrap("~Embarked)
- Apply the theme_minimal() theme and add axis labels, titles, and a legend using labs()
"""

