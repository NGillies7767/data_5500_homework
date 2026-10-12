import pandas as pd

"""
Programming Activity 1

Create a DataFrame named temperatures that contains temperature readings for three people.
Each person should have three temperature readings representing Morning, Afternoon, and Evening.
Choose your own names and temperature values. Label the rows Morning, Afternoon, and Evening, then print the completed DataFrame.
"""

times = ["Morning", "Afternoon", "Evening"]
temps = {"Joseph": [92, 86, 80], "Susan": [77, 70, 67], "Daniel": [102, 98, 81]}

temps_df = pd.DataFrame(temps, index=times)
print(temps_df)

"""
Programming Activity 2

Using the temperatures DataFrame you created in Activity 1, use loc to select and print the Morning temperature readings for all three people.
Then, use loc to select and print the Morning and Afternoon temperature readings for two people of your choice.
"""

morning_temps = temps_df.loc["Morning"]
print(morning_temps)

low_morning_temps = temps_df.loc[["Morning", "Afternoon"], ["Joseph", "Susan"]]
print(low_morning_temps)

"""
Programming Activity 3

Use the describe method to display descriptive statistics for your temperatures DataFrame.
Then, sort the DataFrame so that the column names are in alphabetical order and print the sorted DataFrame.
"""

temps_df_desc = temps_df.describe()
print(temps_df_desc)

sorted_temps_df = temps_df.sort_index(axis=1, ascending=True)
print(sorted_temps_df)