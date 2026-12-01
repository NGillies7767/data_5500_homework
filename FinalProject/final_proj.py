### Requirements for Final Proj:

## Obtaining data from a web JSON API (40 points)
#   API must update daily or weekly
#   API must return at least 100 items of data

## Storing the data in CSV files on your GitHub repository (40 points)
#   CSV files must have at least two columns of data (three is preferred)

## The ability to add new data to your dataset.  Meaning, tomorrow you can run your program again, and it will go get the latest data, and run your analysis again (40 points)
#   Code must append new rows of data to pre-existing .csv files
#   Code must NOT overwrite pre-existing data

## Perform analysis on the data. (40 points)
#   Analysis can include a variety of forms of analysis (min/max/mean/trends/comparisons). Analysis should pertain to your project.
#   Come talk to us if you can't figure out an analysis to run. 

## Store your results in a results.json file on your GitHub repository server (40 points)
#   .json results should be interpretable with the help of your video submission (see below)
#   .json file will be overwritten each time code with results from latest analysis

## You MUST sign up for a code review to present your final project to the professor or the TAs.
## Code reviews must be completed no later than the last day of finals week, NO EXCEPTIONS.
## You are welcome to do a code review as soon as you have the project completed. No need to wait until finals week.

import json, os
from dotenv import load_dotenv

load_dotenv()
OW_key = os.getenv("OW_key") # retrieve OpenWeather API key
US_ISO = 840 # ISO-3166 code for USA
zip_codes = 84015 # zip codes in UT, USA

# http://api.openweathermap.org/geo/1.0/zip?zip={zip code},{country code}&appid={API key} # Geocoding API
# 
