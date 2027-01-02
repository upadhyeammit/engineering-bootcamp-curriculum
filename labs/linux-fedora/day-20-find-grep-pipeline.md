# Day 20 Lab — Find and Grep Pipeline

## Purpose

Search a small fixture tree with `find` and `grep`, connect the tools with a pipeline, and explain what each stage does. This is the one mandatory core task for Day 20.

## Workbook alignment

- **Day:** 20
- **One mandatory core task:** Build a `find`/`grep` pipeline to locate expected matches in the supplied Day 20 fixture tree; show the commands and explain each stage without modifying source files.
- **Read first:** [Linux Lesson 02 — File Search and Pipelines](../../subjects/linux-fedora/lessons/02-search-and-pipelines.md)
- **Fixture:** [Day 20 fixture tree](../data/day20/) — copy the `day20` folder into your project folder before searching.
- **Workbook scope note:** Counting `ERROR` lines, separate stdout/stderr redirection, `sort`/`uniq -c`, saving a report file and other shell extensions are optional reinforcement. The mandatory task is the `find`/`grep` pipeline and its explanation.
- **Optional today:** Counting comparisons, separate stdout/stderr redirection, `sort`/`uniq -c`, saving `output/report.txt`, extra searches for `WARN`/`INFO`/repeated IPs, daily DSA Fibonacci (memoised). They are not additional required deliverables.

## Starting state

You have completed Day 19 and can navigate with `pwd`, `ls` and `cd`.

## Safety boundary

- Search only the copied Day 20 practice tree inside `~/engineering/day20`. Do not run recursive searches against `/`, `$HOME` or system directories.
- Do not edit, move or delete the fixture source files. Copy them first and search the copy.
- Use no `sudo`.
- Quote the search patterns, e.g. `-name "*.log"`.

## The fixture

The fixture contains:

```text
logs/app.log           7 log lines
logs/worker.log        5 log lines
notes/practice-notes.txt  3 non-log lines
```

The two log files contain **exactly 12 log lines total**. `notes/practice-notes.txt` is not a log file.

## Exact instructions

### 1. Copy the fixture

From the curriculum repository root:

```bash
mkdir -p ~/engineering/day20
cp -r labs/data/day20 ~/engineering/day20/
cd ~/engineering/day20/day20
pwd
find . -type f
```

Expected regular files:

```text
./logs/app.log
./logs/worker.log
./notes/practice-notes.txt
```

### 2. Locate the log files with `find`

```bash
find logs -type f -name "*.log"
```

Expected two files: `logs/app.log` and `logs/worker.log`.

Check that the non-log file is not returned by that command:

```bash
find . -type f -name "*.txt"
```

Expected: `./notes/practice-notes.txt`.

### 3. Search inside the logs with `grep`

First search one file directly:

```bash
grep -n "ERROR" logs/app.log
```

Then search all log files:

```bash
grep -nH "ERROR" logs/*.log
```

Expected four `ERROR` matches:

```text
logs/app.log:3:ERROR 10.0.0.8 request failed
logs/app.log:5:ERROR 10.0.0.5 timeout
logs/worker.log:2:ERROR 10.0.0.8 worker failed
logs/worker.log:5:ERROR 10.0.0.9 job aborted
```

### 4. Build the required `find`/`grep` pipeline

Connect `find` to `grep` with a pipe. Because these fixture file names contain no spaces, `xargs` is one supported approach:

```bash
find logs -type f -name "*.log" | xargs grep -nH "ERROR"
```

Another supported approach:

```bash
find logs -type f -name "*.log" -exec grep -nH "ERROR" {} +
```

Both should produce the four `ERROR` matches above. Choose one approach for your evidence. Explain each stage:

1. `find logs -type f -name "*.log"` finds the two log files.
2. `|` sends the file list to the next stage.
3. `xargs` (or `-exec`) passes the file names to `grep`.
4. `grep -nH "ERROR"` prints matching lines with file name and line number.

### 5. Confirm source files are unchanged

Check the copied fixture still contains all files with the same content. If you check the repository originals with `git status --short`, they should not be modified.

## Evidence to submit

Save in `~/engineering/day20/` or your journey notes:

- the `find` command showing the log files (and the non-log `practice-notes.txt` check);
- the working `find`/`grep` pipeline command;
- the four expected `ERROR` matches with file names and line numbers;
- a comparison with the documented expectations;
- a plain-language explanation of each pipeline stage (stdin/stdout and what changes at each step);
- confirmation that the source fixture files were not modified.

## Acceptance criteria

- [ ] Locate all four `ERROR` lines across the two `.log` files (`app.log` lines 3 and 5; `worker.log` lines 2 and 5).
- [ ] Show and explain a working `find`/`grep` pipeline.
- [ ] Correctly state that `notes/practice-notes.txt` is not a log file.
- [ ] Demonstrate that the source fixture files were not modified.
- [ ] No recursive search against `/`, `$HOME` or system directories; no `sudo`.

## Documented expected matches for optional practice

These are correct for the supplied fixture (case-sensitive, searched only in the copied `day20` tree):

| Search or check | Expected | Optional? |
|---|---|---|
| `find logs -type f -name "*.log"` | 2 files: `logs/app.log`, `logs/worker.log` | Required support |
| `find . -type f -name "*.txt"` | 1 file: `./notes/practice-notes.txt` | Required support |
| `grep -nH "ERROR" logs/*.log` | 4 matches | Required support |
| `WARN` lines | 3 matches: `app.log:2`, `app.log:6`, `worker.log:3` | Optional |
| `INFO` lines | 5 matches: `app.log:1`, `app.log:4`, `app.log:7`, `worker.log:1`, `worker.log:4` | Optional |
| `ERROR` via `grep -c` / `wc -l` | 4 total (2 in each log file) | Optional |
| Repeated IP `10.0.0.5` | 4 lines: `app.log:1,2,5`, `worker.log:3` | Optional |
| Repeated IP `10.0.0.8` | 4 lines: `app.log:3,4`, `worker.log:1,2` | Optional |
| Repeated IP `10.0.0.9` | 4 lines: `app.log:6,7`, `worker.log:4,5` | Optional |

## Optional practice (not required)

- Compare `grep -c "ERROR" logs/app.log` with `grep -nH "ERROR" logs/*.log | wc -l`.
- Split stdout and stderr redirection in a safe command.
- Run `grep -hoE "10\.0\.0\.[0-9]+" logs/*.log | sort | uniq -c` to count repeated IPs.
- Save a small report under `~/engineering/day20/output/report.txt`.
- Repeat the extra searches for `WARN`, `INFO` and repeated IPs.
- Complete the daily DSA memoised Fibonacci practice.

## Mentor checkpoint

Before running commands, ask the learner to predict which files `find` returns and how many `grep` matches should appear. Ask them to explain what travels through the pipe and what each stage changes. Verify the four matches and that the fixture files are unchanged.
