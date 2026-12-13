### Requirements for Final Proj:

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

import csv, json, os, requests

def __apiRequest(subject: str, page: int, limit: int, ebook_access: bool):
    # Returns a list of works with a certain subject, with pagination, limit (being total works displayed per call), 
    # and if works possesses ebook access.

    offset = page * limit
    req = requests.get(f"http://openlibrary.org/subjects/{subject}.json?offset={offset}&limit={limit}&ebooks={ebook_access}")
    subj_dict = json.loads(req.text)
    return subj_dict

def subjectRequest(subject = str, call_limit = 10, ebook_access = True):
    # Creates dictionary of books relating to a subject, where call_limit is book limit per call, and ebook_access returns ebooks only
    print(f"--- Requesting books under subject: {subject} ---")
    all_works = [] # empty list to store all works
    last_page = False # indicates last page of works
    page = 0 # current page of total works
    total_books = 0 # total books added

    # While we have a next page of works available, iterate through each page of works
    while not last_page:
        # Call subject, create list of works
        temp_subj_page = __apiRequest(subject, page, call_limit, ebook_access)
        temp_works_dict = temp_subj_page["works"]

        # If page has less than call_limit, then this is last iteration
        if len(temp_works_dict) < call_limit:
            last_page = True

        # For each work, append relevant information to dictionary
        # Relevant info: index (identifier), cover_id (2nd identifier), title, authors, public scan available, full text available
        for work in temp_works_dict:
            cover_id = work["cover_id"]
            if cover_id == None:
                cover_id = "NA"
            title = work["title"]
            authors = []
            for author in work["authors"]:
                authors.append(author["name"])
            public_scan = work["public_scan"]
            fulltext = work["has_fulltext"]
            indv_work_dict = {"cover_id": cover_id, "title": title, "authors": authors, "pub_scan": public_scan, "has_fulltext": fulltext}
            all_works.append(indv_work_dict)
            total_books += 1
        
        # Iterate to next page
        print(f"Books indexed: {total_books}...")
        page += 1

    # Save compiled works to CSV file, then return
    subj_dict = {"total_works": total_books, "works": all_works}
    __savetoCSV(subject, all_works)
    return subj_dict

def __savetoCSV(name: str, data: dict):
    # Save data to CSV file. If the file already exists, then it appends new data to file.

    cols = list(data[0].keys()) # gets column names from first entry
    file_exists = os.path.isfile(f"FinalProject/{name}.csv") # checks if file exists
    
    # If the file exists, read current CSV file
    if file_exists:
        # Read rows we currently possess
        curr_rows = []
        with open(f"FinalProject/{name}.csv", "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                curr_rows.append(row)

        # Compare to data we are adding, only keep new data
        new_data = []
        for line in data:
            found = False
            line_vals = []
            # Remove Windows specific control characters (\r\n), which are lost in translation to CSV
            for i in list(line.values()):
                val = str(i)
                val = val.split("\r\n")
                val = "\n".join(val)
                line_vals.append(val)
            for row in curr_rows:
                row_vals = list(row.values())
                if line_vals == row_vals:
                    found = True
                    break
            if not found:
                print(line)
                new_data.append(line)

        # Check how much new data is being added, print custom message
        new_row_len = len(new_data)
        if new_row_len > 0:
            print(f"--- New data found! Adding {new_row_len} books... ---\n")
        else:
            print(f"--- No new data found, no changes to {name}.csv ---\n")
            return

    # Depending on existence of file, write to CSV file
    with open(f"FinalProject/{name}.csv", "a") as file:
        writer = csv.DictWriter(file, fieldnames=cols)
        if not file_exists:
            writer.writeheader()
            writer.writerows(data)
            print(f"--- {name}.csv created, data written! ---\n")
        else:
            writer.writerows(new_data)
            print(f"--- Appended {new_row_len} to {name}.csv! ---\n")


call_limit = 50
subjects = ["Python", "Java", "Javascript"]
for subject in subjects:
    dict = subjectRequest(subject, call_limit=call_limit)
print("--- All books saved to CSV files! ---\n")