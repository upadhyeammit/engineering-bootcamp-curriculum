# Lesson 06 — Files, CSV, and JSON

## Workbook alignment
- **Day:** 6
- **Mandatory core task:** Read students.csv and print the average marks.
- **Prerequisites:** Variables, numeric conversion, loops and basic collections.
- **Scope boundary:** Use the standard-library csv module. JSON is optional today. Exception handling is taught on Day 10.

## Learning objectives
I can explain why programs use files, read a text file, describe a CSV row and header, use csv.DictReader, and calculate an average from numeric CSV fields.

## New words
| Term | Plain-language meaning |
|---|---|
| CSV | A plain-text format for rows and columns |
| Header | The first row that names the columns |
| Row | One record in a table |
| Field | One value in a row |
| Serialization | Converting data into a form that can be stored or transferred |

## 1. Read a text file
~~~python
with open("notes.txt", "r", encoding="utf-8") as file:
    contents = file.read()
print(contents)
~~~
The with statement closes the file automatically. In this example, the filename is resolved relative to the program's current working directory.

## 2. Read a CSV file
Example:
~~~text
name,marks
Asha,80
Ravi,65
~~~
The import statement here makes Python's built-in CSV tools available. You only need to recognise this use of an existing standard-library module; creating your own modules and packages is taught on Day 9.\n\nUse DictReader when the first row contains column names:
~~~python
import csv

with open("students.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row["name"], row["marks"])
~~~
CSV fields are read as text. Convert a numeric field before doing arithmetic:
~~~python
mark = float(row["marks"])
~~~

## 3. Calculate an average
Keep a running total and a count while visiting each row. Divide the total by the count. The supplied dataset has five rows, so the result can be checked by hand.

## 4. JSON overview
JSON is a text format commonly used to exchange structured data. Python's json module can write and read JSON:
~~~python
import json
student = {"name": "Asha", "marks": 80}
with open("student.json", "w", encoding="utf-8") as file:
    json.dump(student, file, indent=2)
with open("student.json", "r", encoding="utf-8") as file:
    loaded_student = json.load(file)
print(loaded_student)
~~~
This is optional today; it is not a second required deliverable.

## Mandatory core task — CSV average report
**Task:** Build csv_report.py to read students.csv and print the average marks.

**Deliverable:** csv_report.py and its output.

**Acceptance criteria:**
- Use Python's csv module to read all five data rows.
- Convert the marks field to a number before adding it.
- Calculate and print the average.
- Verify the result: total 380, count 5, average 76.0.

**Validation:** Run from the project directory with the supplied file in that directory. Robust missing-file and malformed-data handling is deferred until exception handling is taught on Day 10.

## Optional practice
Print each student's name and mark. Save a small dictionary to JSON and read it back.

## Common mistakes
- Forgetting to convert a numeric CSV field.
- Dividing by the wrong count.
- Running from a directory that does not contain the file.
- Forgetting to close a file when not using with.

## Check your understanding
1. What is a CSV header?
2. What does DictReader return for each row?
3. Why must the marks field be converted before addition?
4. How do you calculate an average?
5. What does with do when working with a file?
