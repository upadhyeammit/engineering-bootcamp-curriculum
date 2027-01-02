# Shared Lab Data

These files are synthetic teaching fixtures. They do not contain real student or personal data.

Keep the originals in the curriculum repository unchanged. Copy the fixture into your Day project folder before editing or running your program against it.

## students.csv

Used by the Day 6 Python CSV report task.

- Header: name, marks
- Rows: 5
- Total marks: 380
- Expected average: 76.0

The learner should copy the file into the Day 6 project directory before running `csv_report.py`.

## Day 13 — sample.log

Used by the Day 13 generator lab with `read_lines(path)` and `error_lines(path)`.

- Total lines: 8, including one blank line.
- Expected `read_lines` yielded lines: 7 (blank line skipped; newline terminator removed).
- Expected `error_lines` yielded lines: 2 uppercase `ERROR` lines:
  - `ERROR database connection failed`
  - `ERROR timeout while contacting upstream`
- Contains one lowercase `error` line that must not match the required uppercase `ERROR` filter.

Copy `day13/sample.log` into the learner's Day 13 project folder.

## Day 14 — student_records.json

Used by the Day 14 sorting lab as the reference copy of the fixed eight-record list. The workbook core task asks for `scores.py` to define the fixed list of dictionaries; do not require JSON loading for the core task.

Each record has `name`, `score` and `department`.

- Score ties: Aarav and Anaya at `96`; Isha, Mira and Riya at `91`.
- Failing scores: Kabir `45` and Neel `0`.
- The `91` tie sits at the third-place cutoff.
- Expected full order by score descending, name ascending: Aarav 96, Anaya 96, Isha 91, Mira 91, Riya 91, Dev 84, Kabir 45, Neel 0.
- Expected top three: `1. Aarav: 96`, `2. Anaya: 96`, `3. Isha: 91`.
- Optional extensions use the same records: six students score at least 60; unique departments are `Computer`, `Electronics`, `IT`.

## Day 15 — Debugging and logging fixtures

Used by the Day 15 lab. Copy these files into the learner's Day 15 project folder before editing.

- `day15/buggy_debug.py` — deliberately contains three independent defects for `pdb`: an off-by-one loop boundary in `average_score`, a wrong variable reference in `highest_score` and a division-by-zero denominator in `percentage`. It has no comments revealing the defect locations. Do not edit the original.
- `day15/logging_demo.py` — starter script with TODO comments for the required WARNING and ERROR calls. INFO start/completion calls and basic logging configuration are already present.
- `day15/rows_good.csv` — three valid name/mark rows; expected log levels are INFO start and INFO completed only.
- `day15/rows_with_bad_row.csv` — three rows with line 2 as `Ravi,not-a-number`; expected log levels are INFO start, WARNING for skipped malformed row at line 2, INFO completed.

The missing-file scenario uses a nonexistent path such as `missing.csv`; expected log levels are INFO start, ERROR naming the path, then a clean return with no traceback.
