# Day 6 Lab — Student CSV Average

## Workbook alignment
- **Day:** 6
- **One mandatory core task:** Read students.csv and print the average marks.
- **Read first:** subjects/python/lessons/06-files-csv-and-json.md
- **Optional today:** JSON round-trip demonstration.
- **Deferred:** Friendly missing-file and malformed-data handling can be revisited after exceptions are taught on Day 10.

## Goal
Read all student rows from a CSV file and calculate the average mark.

## Prepare the project

From the root of your cloned curriculum repository, run:

```bash
mkdir -p ~/engineering/day06
cp labs/data/students.csv ~/engineering/day06/students.csv
cd ~/engineering/day06
pwd
```

The copy command assumes your current directory is the curriculum repository root (the folder containing `labs/`). Then create `csv_report.py` in `~/engineering/day06` and use Python's standard-library `csv` module. Keep the repository's original fixture unchanged.

## Requirements
1. Open the file with newline="" and encoding="utf-8".
2. Use csv.DictReader so columns can be accessed by name.
3. Read each row and convert marks to a number.
4. Keep a running total and row count.
5. Calculate and print the average.

Do not use pandas or database code. Do not make exception handling a required part of this task.

## Expected result
- Total marks: 380
- Number of students: 5
- Average marks: 76.0

Check by hand: (80 + 65 + 90 + 75 + 70) / 5 = 76.0.

## Verification
The program must read all five rows, not just the first one.

## Evidence
Save csv_report.py and a short terminal output capture or text note showing the average. Explain what DictReader returns for each row.

## Definition of done
The program reads the supplied CSV, calculates 76.0 and the learner can explain the total, count and division.

## Optional practice
Print each student's name and mark. Save a small dictionary to JSON and read it back. After Day 10, revisit friendly handling of a missing file or invalid mark.
