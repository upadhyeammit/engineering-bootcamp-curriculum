# Python

## Learning goal

Write small, readable Python programs; understand what each part does; and debug common errors without relying on copied solutions.

## How this module fits the 60-day workbook

The workbook is the source of truth for the daily order and the one mandatory core task per day. The core task is the only required deliverable for that day; all other exercises and subject blocks must be labelled as optional practice, Good to know, or Explore later. Lesson notes and notebooks support learning and practice, but must not quietly create extra completion requirements. Keep the workbook and repository aligned.

| Workbook day | Daily focus | Supporting material in this repository |
|---|---|---|
| 1 | Python execution, values, expressions, strings, variables, input and conversion | Lessons [01](lessons/01-running-python-and-values.md) and [02](lessons/02-variables-input-and-conversion.md); [Notebook 01](notebooks/01-running-python-and-values.ipynb) |
| 2 | Boolean logic and conditionals | Lesson [03](lessons/03-comparisons-and-conditions.md) |
| 3 | Loops and repetition | Lesson [04](lessons/04-loops-and-repetition.md); [Notebook 04](notebooks/04-loops-and-repetition.ipynb) |
| 4 | DSA string traversal and counting (Python string methods support the DSA core task) | [DSA string traversal lesson](../dsa/lessons/01-string-traversal-and-counting.md); [Day 4 lab](../../labs/python-foundations/day-04-count-vowels.md) |
| 5 | Lists, tuples, sets and dictionaries | [Lesson 05](lessons/05-collections-and-dictionaries.md); [Day 5 lab](../../labs/python-foundations/day-05-phonebook.md) |
| 6 | Files, CSV and JSON | [Lesson 06](lessons/06-files-csv-and-json.md); [Day 6 lab](../../labs/python-foundations/day-06-csv-report.md); [students.csv fixture](../../labs/data/students.csv) |
| 7 | Functions and return values | [Lesson 07](lessons/07-functions-and-return-values.md); [Day 7 lab](../../labs/python-foundations/day-07-functions.md) |
| 8 | DSA milestone: valid palindrome (supporting Python: function arguments and scope) | [DSA Lesson 02](../dsa/lessons/02-valid-palindrome.md); [Day 8 DSA lab](../../labs/dsa/day-08-valid-palindrome.md); supporting [Lesson 08](lessons/08-function-arguments-and-scope.md) |
| 9 | Modules, imports and packages | [Lesson 09](lessons/09-modules-and-packages.md); [Day 9 lab](../../labs/python-foundations/day-09-texttools-package.md) |
| 10 | Exceptions and command-line input | [Lesson 10](lessons/10-exceptions-and-cli-input.md); [Day 10 lab](../../labs/python-foundations/day-10-safe-division.md) |
| 11 | DSA milestone: Two Sum (supporting Python: classes and objects) | [DSA Lesson 03](../dsa/lessons/03-two-sum.md); [Day 11 DSA lab](../../labs/dsa/day-11-two-sum.md); supporting [Lesson 11](lessons/11-classes-and-objects.md) |
| 12 | Inheritance, composition and OOP; Gate G2 | [Lesson 12](lessons/12-inheritance-composition-and-oop.md); [Day 12 lab](../../labs/python-foundations/day-12-notifier-oop.md); [Gate 12](../../assessments/gate-12-functions-modules-oop.md) |
| 13 | Generators and log processing | [Lesson 13](lessons/13-generators.md); [Day 13 lab](../../labs/python-foundations/day-13-log-generators.md); [sample.log](../../labs/data/day13/sample.log) |
| 14 | Comprehensions and deterministic record sorting | [Lesson 14](lessons/14-comprehensions-and-sorting.md); [Day 14 lab](../../labs/python-foundations/day-14-top-three-students.md); [student records fixture](../../labs/data/day14/student_records.json) |
| 15 | Debugging with `pdb` and application logging | [Lesson 15](lessons/15-debugging-and-logging.md); [Day 15 lab](../../labs/python-foundations/day-15-debugging-and-logging.md); [Day 15 fixtures](../../labs/data/README.md) |
| 16 | DSA milestone: Valid Parentheses using a stack | [DSA Lesson 04](../dsa/lessons/04-valid-parentheses.md); [Day 16 DSA lab](../../labs/dsa/day-16-valid-parentheses.md); optional supporting [Lesson 16 preview](lessons/16-virtual-environments-preview.md) |
| 17 | Project virtual environment and unit testing with pytest; Gate G3 | [Lesson 17](lessons/17-unit-testing-with-pytest.md); [Day 17 lab](../../labs/python-foundations/day-17-pytest-project.md); [Gate 18](../../assessments/gate-18-python-engineering.md) |
| 18 | DSA milestone: Maximum Average Subarray I using sliding window; Gate G3 | [DSA Lesson 05](../dsa/lessons/05-maximum-average-subarray.md); [Day 18 DSA lab](../../labs/dsa/day-18-maximum-average-subarray.md); optional supporting [Lesson 18 preview](lessons/18-ruff-and-pep8-preview.md) |

The day mapping follows the workbook's first eighteen days. Lesson numbers are concept lessons, not a claim that each lesson equals one workbook day. On Days 8, 11, 16 and 18 the mandatory core task is the DSA milestone; the Python topics for those days are supporting/optional learning, not a second required deliverable. The Day 16 virtual-environment preview and Day 18 Ruff/PEP 8 preview are optional supporting material. The Day 14 optional filtering, unique-department and name-to-score outputs are also excluded from the mandatory task and Gate G3.

## Full subject progression

1. Running Python, values, types, variables, and expressions.
2. Input and output and type conversion.
3. Conditions and Boolean logic.
4. Loops and iteration.
5. Strings and common string operations.
6. Lists, tuples, sets, and dictionaries.
7. Reading and writing files, CSV, and JSON.
8. Functions, parameters, return values, and scope.
9. Modules and imports.
10. Exceptions and basic error handling.
11. Classes, objects, composition, and polymorphism.
12. Generators and comprehensions.
13. Virtual environments, testing, debugging, logging, and code quality.
14. Small integrated programs.

This broader sequence continues into later workbook blocks; it is not extra work to add to the first six days.

## Practice principles

- Predict the output before running code.
- Trace variables through each iteration of a loop.
- Write small functions with clear names.
- Test normal, boundary, and invalid inputs.
- Read the full traceback and identify the line that failed.
- Explain why a solution works, not only what output it prints.

## Notebook use

Use Jupyter notebooks for guided exploration and visualising intermediate results. Use normal `.py` files for complete programs, reusable code, and DSA solutions. A notebook is a learning aid, not a substitute for understanding or writing ordinary Python programs.

## Evidence

Keep independent exercises, small programs, test cases, and short explanations in the learner's journey repository. Follow the workbook's exact deliverable names, validation inputs, and completion criteria.
