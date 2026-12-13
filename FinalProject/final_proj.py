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

import json, os, requests
from dotenv import load_dotenv

def subjectRequest(subject = str, page = 0, limit = 10, offset = int):
    # Returns a list of works with a certain subject, with the page being offset of list and limit being total works displayed
    # If not page, using argument offset will override page requirement
    if not offset:
        offset = page * limit
    req = requests.get(f"http://openlibrary.org/subjects/{subject}.json?offset={offset}&limit={limit}")
    subj_dict = json.loads(req.text)
    return subj_dict

load_dotenv()

last_page = False # indicates last page of works
page = 0 # current page of total works
call_limit = 15 # limit of works displayed per API call

# While we have a next page of works available
while not last_page:
    # Call subject of python, create list of works (limit=15)
    python_subj_dict = subjectRequest("python", page=page, limit=call_limit)
    python_works_dict = python_subj_dict["works"]
    call_limit = python_subj_dict

    # If page has less than 15, then this is last iteration
    if len(python_works_dict) < call_limit:
        last_page = True

    # For each work, append to dictionary
    for work in python_works_dict:
        print(i)
        print(work["title"])
        i+=1
    page += 1