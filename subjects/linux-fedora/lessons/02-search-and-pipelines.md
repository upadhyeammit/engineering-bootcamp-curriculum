# Linux Lesson 02 — File Search and Pipelines

## Workbook alignment

- **Day:** 20
- **Block:** B — Main lab
- **Prerequisites:** Day 19 filesystem navigation and paths.
- **Mandatory core task:** Build a `find`/`grep` pipeline using `find` and `grep` to locate matching text in the supplied Day 20 practice files; show the command used and explain each pipeline stage without modifying source files.
- **Optional today:** Counting `ERROR` lines with `grep -c`/`wc -l`, separate stdout/stderr redirection, `sort`/`uniq -c`, saving an optional report file, daily DSA Fibonacci (memoised) and extra searches. These are reinforcement only.

## Learning objectives

By the end of this lesson, I can:

- use `find` to locate files by name and type;
- use `grep` to find lines containing matching text;
- explain stdin, stdout and stderr in plain language;
- combine commands with the pipe operator `|`;
- read file names and line numbers in search results;
- describe what each stage of my search pipeline does.

## New words

| Word | Plain-language meaning |
|---|---|
| `find` | A command that searches a folder tree for matching files and folders. |
| `grep` | A command that searches text and prints lines that match a pattern. |
| Pattern | The text or pattern I am looking for, such as `ERROR`. |
| Pipeline | Commands connected with `|` so the output of one becomes the input of the next. |
| stdin | Standard input: information a command reads. |
| stdout | Standard output: normal results a command prints. |
| stderr | Standard error: error messages a command prints separately from normal output. |
| Option/flag | A setting added after a command, such as `-type f` or `-n`. |

## Mental model: search, then match

Two different questions need two tools:

1. **Where are the files?** Use `find`.
2. **Which lines in those files match?** Use `grep`.

A simple search pipeline is:

```text
find produces file names  |  grep searches their text
```

The vertical bar `|` is called a **pipe**. It connects stdout of the command on the left to stdin of the command on the right. Both commands still run as separate stages.

## 1. Finding files with `find`

`find` starts from a folder and looks inside it:

```bash
find logs -type f -name "*.log"
```

- `logs` — the folder to search.
- `-type f` — keep regular files only.
- `-name "*.log"` — keep names ending in `.log`.
- Quotes around `"*.log"` stop the shell from expanding `*` before `find` sees it.

Without `-name`, `find logs -type f` lists every regular file under `logs`, including files in subfolders.

## 2. Finding text with `grep`

`grep` reads text and prints matching lines:

```bash
grep -n "ERROR" logs/app.log
```

- `-n` shows the line number.
- `"ERROR"` is the text to find.
- `logs/app.log` is the file to search.

Useful basic options:

| Option | Meaning |
|---|---|
| `-n` | Show line numbers. |
| `-H` | Show the file name with each match (useful for multiple files). |
| `-R` | Search files inside folders recursively. |
| `-l` | Show only file names that contain a match. |
| `-i` | Ignore uppercase/lowercase differences. |
| `-c` | Count matching lines instead of printing them. |

For this lesson, the minimum tools are `find`, `grep -nH` and the pipe.

## 3. Connecting `find` and `grep`

`grep` accepts file names as arguments. `xargs` reads lines from stdin and places them as arguments on the next command. For the supplied fixture, whose log names contain no spaces, this pipeline works:

```bash
find logs -type f -name "*.log" | xargs grep -nH "ERROR"
```

Read it left to right:

1. `find logs -type f -name "*.log"` lists the matching `.log` files.
2. `|` sends that list to `xargs`.
3. `xargs` runs `grep -nH "ERROR"` with those file names.
4. `grep` prints each matching line with file name and line number.

Another supported approach is `find ... -exec grep ... {} +`, which asks `find` to run `grep` for its matches. Use one clear approach in your evidence and explain it; the lab accepts a working `find`/`grep` pipeline or combined search.

## 4. Read the output carefully

A match looks like:

```text
logs/app.log:3:ERROR 10.0.0.8 request failed
```

This means:

- file: `logs/app.log`
- line number: `3`
- matching line: `ERROR 10.0.0.8 request failed`

An `ERROR` line is not the same as a `WARN` line or an `INFO` line. Matching is case-sensitive unless `-i` is used.

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

Before copying the fixture, predict:

1. Which files will `find logs -type f -name "*.log"` return?
2. How many `ERROR` lines will `grep` find in the supplied two log files?
3. Will `notes/practice-notes.txt` appear when searching for `*.log`? Why or why not?

Write your answers, then complete the [Day 20 lab](../../../labs/linux-fedora/day-20-find-grep-pipeline.md) and compare.

## Common mistakes

| Mistake | What happens | Correction |
|---|---|---|
| Forgetting quotes around `"*.log"` | The shell may expand `*` in the current folder before `find` runs. | Quote the pattern: `-name "*.log"`. |
| Searching from `/` or your whole home directory | The search is slow and touches unrelated files. | Search only the copied Day 20 practice folder. |
| Using `grep` without file names | `grep` waits for typed input from stdin. | Give a file or send file names from `find`. |
| Confusing file search with text search | `find` finds names; `grep` finds matching text inside files. | Use both for the two questions. |
| Editing a fixture to make output “cleaner” | Source evidence is changed. | Keep source fixtures unchanged; search a copy. |
| Forgetting what `|` does | Commands appear unrelated. | Remember: left stdout becomes right stdin. |

## Check your understanding

1. What question does `find` answer? What question does `grep` answer?
2. What does `|` do?
3. What does `-n` add to `grep` output?
4. Why does `-name "*.log"` not match `practice-notes.txt`?
5. What is one way to make a search safer and narrower?

## Mandatory core task

Complete the [Day 20 lab](../../../labs/linux-fedora/day-20-find-grep-pipeline.md) using the supplied fixture under `labs/data/day20/`.

**Deliverable:** One evidence item showing the `find` command, the `find`/`grep` pipeline, expected matching lines with file names and line numbers, and a plain-language explanation of each stage. Source files remain unchanged.

## Reflection

- What can I now do?
- Which pipeline stage is still unclear?
- What evidence shows that I can explain my search?
