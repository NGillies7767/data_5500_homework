### Final Project: Nicolis Gillies:

# Analysis Question: The availability of e-books for popular coding languages (on Open Library)

import csv # csv: For saving data to csv files
import json # json: Similarly, saves information to json files (specifically, analysis results)
import os # os: Interactivity with existing files (specifically for saving and prevention of overwriting existing files)
import requests # requests: Allows the requesting of data from APIs (Open Library is in use)

def __apiRequest(subject: str, page: int, limit: int, ebook_access: bool):
    # Returns a list of works with a certain subject, with pagination, limit (being total works displayed per call), 
    # and if works possesses ebook access.

    offset = page * limit
    req = requests.get(f"http://openlibrary.org/subjects/{subject}.json?offset={offset}&limit={limit}&ebooks={ebook_access}")
    subj_dict = json.loads(req.text)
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
        print(f"Books read: {total_books}...")
        page += 1

    # Save compiled works to CSV file, then return
    subj_dict = {"total_works": total_books, "works": all_works}
    __savetoCSV(subject, all_works)
    return subj_dict

class subjectDists():
    # subjectDists acts as a compendium for storing information related to each book subject
    # Will provide information to the distribution of authors, publicly available scans, and full text availability

    def __init__(self, subject: str, data: dict):
        self.data = data["works"]
        self.subject = subject
        self.total_works = data["total_works"]

        q1_index = [self.total_works // 4, abs(-self.total_works // 4)]
        median_index = [self.total_works // 2, abs(-self.total_works // 2)]
        q3_index = [(self.total_works * 3) // 4, abs((-self.total_works * 3)// 4)]
        self.quartIndicies = [0, q1_index, median_index, q3_index, self.total_works-1]

    # Finds min, 1st quartile, median, 3rd quartile, max, avg, and total regarding book authors
    def author_analysis(self):
        author_list = []
        for work in self.data:
            authors = work["authors"]
            author_list.append(len(authors))
        sorted_author_list = sorted(author_list)

        total_authors = sum(author_list)
        avg = total_authors / self.total_works

        indices = self.quartIndicies
        min_a = sorted_author_list[indices[0]]
        q1 = (sorted_author_list[indices[1][0]] + sorted_author_list[indices[1][1]]) / 2
        median = (sorted_author_list[indices[2][0]] + sorted_author_list[indices[2][1]]) / 2
        q3 = (sorted_author_list[indices[3][0]] + sorted_author_list[indices[3][1]]) / 2
        max_a = sorted_author_list[indices[4]]

        return {"total_authors": total_authors, "avg": avg, "min": min_a,
                 "q1": q1, "median": median, "q3": q3, "max": max_a}

    # Finds min, 1st quartile, median, 3rd quartile, max, avg, and total regarding books with public scans available
    def public_scan_analysis(self):
        total_pub_scans = 0
        for work in self.data:
            total_pub_scans += work["pub_scan"]
        total_no_pub_scan = self.total_works - total_pub_scans
        percent_pub_scans = (total_pub_scans / self.total_works) * 100
        percent_no_pub_scan = (1 - (percent_pub_scans/100)) * 100

        return {"total_pub_scans": total_pub_scans, "%_pub_scanned": percent_pub_scans,
                 "total_no_pub_scans": total_no_pub_scan, "%_not_pub_scanned": percent_no_pub_scan}

    # Finds min, 1st quartile, median, 3rd quartile, max, avg, and total for books with full text availability
    def full_text_analysis(self):
        total_full_text = 0
        for work in self.data:
            total_full_text += work["has_fulltext"]
        total_no_full_text = self.total_works - total_full_text
        percent_full_text = (total_full_text / self.total_works) * 100
        percent_no_full_text = (1 - (percent_full_text/100)) * 100

        return {"total_full_text": total_full_text, "%_full_text": percent_full_text,
                 "total_no_full_text": total_no_full_text, "%_not_full_text": percent_no_full_text}
   
def saveResults(results: dict):
    # Creates results.json, saves analysis results

    with open("FinalProject/results.json", "w") as file:
        json.dump(results, file, indent=3)
    print("--- Analysis results saved to results.json ---")


# Constants, can change searched subjects for another analysis!
# Recommended call-limit: between 10 and 100 (can only process one call per second)
CALL_LIMIT = 25
SUBJECTS = ["Python", "C", "Java", "Javascript", "SQL"]


### Data Gathering + Data Manipulation:
print("--- Data Gathering + Manipulation ---\n")

# Initialize data dictionary, then get works for each listed subject,
# process any new books added, then add data to dict for analysis
df = {}
for subject in SUBJECTS:
    dict = subjectRequest(subject, call_limit=CALL_LIMIT)
    df[f"{subject}"] = dict
print("--- All books saved to CSV files! ---\n")


### Analysis:
print("--- Distribution Analysis ---")

# Initialize dictionaries to store results
all_works = {"total_works": 0, "total_ps": 0, "total_ft": 0, "total_authors": 0}
json_dict = {}

# For each book subject in the data, find the distributions for authors,
# public scans, and full text availability.
for lang in list(df.keys()):
    dist = subjectDists(lang, df[lang])
    print(f"Subject: {lang}, with {dist.total_works} total e-books available")

    print("\tAuthor Analysis:")
    a_anal = dist.author_analysis()
    print(f"\tTotal Authors: {a_anal["total_authors"]}, Avg. Authors/Book: {round(a_anal["avg"], 2)}")
    print(f"\t5-Stat-Summary: {a_anal["min"], a_anal["q1"], a_anal["median"], a_anal["q3"], a_anal["max"]}\n")

    print("\tPublic Scan Analysis:")
    ps_anal = dist.public_scan_analysis()
    print(f"\tTotal PS: {ps_anal["total_pub_scans"]}\t\t % PS: {round(ps_anal["%_pub_scanned"], 2)}%")
    print(f"\tTotal Not PS: {ps_anal["total_no_pub_scans"]}\t % Not PS: {round(ps_anal["%_not_pub_scanned"], 2)}%\n")

    print("\tFull Text Availability Analysis:")
    ft_anal = dist.full_text_analysis()
    print(f"\tTotal Books w/ FT: {ft_anal["total_full_text"]}\t % w/ FT: {round(ft_anal["%_full_text"], 2)}%")
    print(f"\tTotal Not FT: {ft_anal["total_no_full_text"]}\t % Not w/ FT: {round(ft_anal["%_not_full_text"], 2)}%\n")

    json_dict[lang] = {"subject": dist.subject, "total_works": dist.total_works, "author_analysis": a_anal,
                       "public_scan_analysis": ps_anal, "full_text_analysis": ft_anal}

    # Add info to compilation of all works
    all_works["total_works"] += dist.total_works
    all_works["total_authors"] += a_anal["total_authors"]
    all_works["total_ps"] += ps_anal["total_pub_scans"]
    all_works["total_ft"] += ft_anal["total_full_text"]

# For all subjects, show some compiled statistics
print(f"Subject: All, with {all_works["total_works"]} total e-books available")

print("\tAuthor Analysis:")
all_works["avg_authors"] = all_works["total_authors"]/all_works["total_works"]
print(f"\tTotal Authors: {all_works["total_authors"]}, Avg. Authors/Book: {round(all_works["avg_authors"], 2)}\n")

print("\tPublic Scan Analysis:")
all_works["total_not_ps"] = all_works["total_works"] - all_works["total_ps"]
all_works["%_ps"] = (all_works["total_ps"] / all_works["total_works"]) * 100
all_works["%_not_ps"] = (all_works["total_not_ps"] / all_works["total_works"]) * 100
print(f"\tTotal PS: {all_works["total_ps"]}\t\t % PS: {round(all_works["%_ps"], 2)}%")
print(f"\tTotal Not PS: {all_works["total_not_ps"]}\t % Not PS: {round(all_works["%_not_ps"], 2)}%\n")

print("\tFull Text Availability Analysis:")
all_works["total_not_ft"] = all_works["total_works"] - all_works["total_ft"]
all_works["%_ft"] = (all_works["total_ft"] / all_works["total_works"]) * 100
all_works["%_not_ft"] = (all_works["total_not_ft"] / all_works["total_works"]) * 100
print(f"\tTotal Books w/ FT: {all_works["total_ft"]}\t % w/ FT: {round(all_works["%_ft"], 2)}%")
print(f"\tTotal Not FT: {all_works["total_not_ft"]}\t % Not w/ FT: {round(all_works["%_not_ft"], 2)}%\n")

json_dict["all"] = all_works

# Save analysis results to results.json file
saveResults(json_dict)


### Analysis Interpretation:

# According to Statistica (https://www.statista.com/statistics/793628/worldwide-developer-survey-most-used-languages/),
# ITransition (https://www.itransition.com/developers/in-demand-programming-languages), and the TIOBE index (https://www.tiobe.com/tiobe-index/),
# the most popular programming languages are Python, C/C++/C#, Java, Javascript, and SQL. The ability to utilize these programming languages are vital to the
# modern software world. Ultimately, understanding these languages are important for the maximization of opportunities. Using Open Library, just how available
# are these resources to the public?

# Most code books are available online, with about 45.52% of e-books available in full-text online. However, compared to other coding languages here, Python seems
# to have less than avg. full-text e-books online. However, Python books seem to also have more public-scans of the text available (about 11.68%) compared to the
# average of 2.7%. It seems that Python has more access for resources online, whereas coding languages like Java, C, Javascript, and SQL require payment for access
# to either the full-text or other parts of the text.

# Java seems to have more books available for reading overall (569 books total), and Python has the least number of books available online (137 books total).
# C/C++/C#, Javascript, and SQL have around 250 to 350 books available online, which settle around the average number of books.
# The average number of authors per book is 1.43, to which SQL books have the greatest average of authors per book (1.67/book). Python and C/C++/C# have the lowest
# average authors per book (tie at 1.28/book).

# From these statistics, Python seems to be the most accessible language available online by e-book via Open Library with the most publicly available scans,
# but with less full-text availability. Other coding languages seem to all possess the average percentage of full-text availability, whereas Python has less
# full-text availability from these e-books. When learning these languages, more text is available for C/C++/C#, Java, Javascript, and SQL, but is not
# publicly available.
