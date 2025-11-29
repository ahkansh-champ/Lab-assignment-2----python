# GradeBook Analyzer

This is a small Python program for my college assignment.
It reads student marks from manual input or from a CSV file,
then calculates average, median, min, max, and assigns grades.

## How to run
1. Put `gradebook.py` and optional `students_sample.csv` in the same folder.
2. Open terminal / command prompt.
3. Run:
python gradebook.py

markdown
Copy code
4. Choose menu option 1 (manual) or 2 (CSV).

## CSV format
File must have two columns: Name,Marks,grade
Example:
Name,  Marks,  grade
Alice,    78,       C

## Features
- Manual or CSV input
- Average, Median, Min, Max
- Grade assignment (A,B,C,D,F)
- Pass / Fail lists using list comprehension
- Export results to CSV

## Author
Ansh khan 

Assignment: GradeBook Analyzer
Files submitted:
 - gradebook.py
 - students_sample.csv
 - README.md
