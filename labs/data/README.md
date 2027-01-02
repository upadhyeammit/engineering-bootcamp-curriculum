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

## Day 20 — `day20/` log search fixture

Used by the Day 20 `find`/`grep` pipeline lab. Copy the `day20/` folder into the learner's Day 20 project folder before searching; keep the repository originals unchanged.

Tree:

```text
day20/
├── logs/
│   ├── app.log              # 7 log lines
│   └── worker.log           # 5 log lines
└── notes/
    └── practice-notes.txt   # 3 non-log lines
```

- Total log lines across the two `.log` files: **12** (7 in `app.log`, 5 in `worker.log`).
- `notes/practice-notes.txt` is a non-log text file; it has 3 plain sentences and contains no uppercase `ERROR`, `WARN`, `INFO` or IP addresses.
- Each log line has the form `<LEVEL> <IP> <message>`.

Documented expected matches and counts (case-sensitive, searches confined to the copied fixture):

| Search or check | Expected result |
|---|---|
| `find logs -type f -name "*.log"` | `logs/app.log`, `logs/worker.log` |
| `find . -type f -name "*.txt"` | `./notes/practice-notes.txt` |
| `ERROR` lines | 4: `logs/app.log:3`, `logs/app.log:5`, `logs/worker.log:2`, `logs/worker.log:5` |
| `WARN` lines | 3: `logs/app.log:2`, `logs/app.log:6`, `logs/worker.log:3` |
| `INFO` lines | 5: `logs/app.log:1`, `logs/app.log:4`, `logs/app.log:7`, `logs/worker.log:1`, `logs/worker.log:4` |
| Files containing `ERROR` (`grep -R -l`) | 2: `logs/app.log`, `logs/worker.log` |
| Repeated IP `10.0.0.5` | 4 lines: `app.log:1,2,5`, `worker.log:3` |
| Repeated IP `10.0.0.8` | 4 lines: `app.log:3,4`, `worker.log:1,2` |
| Repeated IP `10.0.0.9` | 4 lines: `app.log:6,7`, `worker.log:4,5` |

Only the `find`/`grep` pipeline and explanation are mandatory; counts, `WARN`/`INFO`/repeated-IP searches and report files are optional reinforcement.

## Day 27 — `day27/marks.txt`

Optional reinforcement fixture for the Day 27 `awk`/`sed` marks report. It contains six simple comma-separated `roll,name,marks` rows (`101,Aarav,88` through `106,Ravi,74`). It is not used by the mandatory Day 27 Maximum Depth of Binary Tree task, and the optional report is not a full CSV parser.
