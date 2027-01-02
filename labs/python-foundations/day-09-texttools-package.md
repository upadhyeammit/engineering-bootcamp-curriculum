# Day 9 Lab — Texttools Package

## Purpose

Create a small Python package with separate modules for normalising text and counting words, then import and combine them from a program at the project root.

## Workbook alignment

- **Day:** 9
- **One mandatory core task:** Create a small `texttools` package with `normalize.py`, `counts.py` and an `app.py` that imports and combines both functions.
- **Read first:** [Lesson 09 — Modules, Imports and Packages](../../subjects/python/lessons/09-modules-and-packages.md)
- **Optional today:** The daily DSA word-frequency problem, the Fedora file-search lab and additional experiments. They are not additional required deliverables.

## Starting state

You have completed Days 7–8 and can:

- define functions with parameters and return values;
- create and run files from a project folder;
- use `pwd` and `ls` to check where you are.

Create a project folder:

```bash
mkdir -p ~/engineering/day09
cd ~/engineering/day09
pwd
```

You should see `day09` as your current folder.

## Required files

Create this exact structure:

```text
day09/
├── app.py
└── texttools/
    ├── __init__.py
    ├── normalize.py
    └── counts.py
```

Use these commands to create the folder and empty files if helpful:

```bash
mkdir -p texttools
touch texttools/__init__.py texttools/normalize.py texttools/counts.py app.py
```

## Exact instructions

### 1. Create the package marker

Put a short comment or docstring in `texttools/__init__.py`, for example:

```python
"""Small text tools package."""
```

This file marks `texttools` as a package in this course. Keep the folder name exactly `texttools`.

### 2. Implement `texttools/normalize.py`

Define:

```python
def clean_text(text):
    ...
```

Required behaviour:

- remove extra whitespace at the start and end of `text`;
- replace any run of whitespace between words with one space;
- return the cleaned string;
- do not convert to lowercase in this function; that is a separate decision;
- return `""` for an empty string.

Examples:

| Input | Expected result |
|---|---|
| `" Hi "` | `"Hi"` |
| `"  red   blue  red "` | `"red blue red"` |
| `"a\tb"` | `"a b"` |
| `""` | `""` |

Hint: `text.split()` and `" ".join(...)` are useful, but make sure you understand what they do before using them.

### 3. Implement `texttools/counts.py`

Define:

```python
def count_words(text):
    ...
```

Required behaviour:

- count words separated by whitespace;
- return an integer;
- return `0` for empty text or text containing only spaces.

Examples:

| Input | Expected result |
|---|---|
| `"red blue red"` | `3` |
| `"a   b"` | `2` |
| `""` | `0` |
| `"   "` | `0` |

### 4. Create `app.py` at the day09 root

`app.py` must:

1. import `clean_text` from `texttools.normalize`;
2. import `count_words` from `texttools.counts`;
3. use a sample string such as `"  red   blue  red  "`;
4. call both functions;
5. print the cleaned text and the word count.

Use clear labels. A sample output is:

```text
Cleaned: red blue red
Word count: 3
```

### 5. Run `app.py` from the project root

```bash
cd ~/engineering/day09
python3 app.py
```

The command must be run from `day09`, not from `~` and not from inside `texttools/`.

Expected output for the sample above:

```text
Cleaned: red blue red
Word count: 3
```

### 6. Run the workbook import check

From the same `day09` folder:

```bash
python3 -c 'from texttools.normalize import clean_text; print(clean_text(" Hi "))'
```

Expected output:

```text
Hi
```

Now check word counting directly:

```bash
python3 -c 'from texttools.counts import count_words; print(count_words("a   b"))'
```

Expected output:

```text
2
```

## Expected behaviour

- `python3 app.py` works from `~/engineering/day09`.
- Importing `texttools.normalize.clean_text` works.
- Importing `texttools.counts.count_words` works.
- Both functions return values; they do not print or ask for input.
- The package contains `__init__.py`.

## Acceptance criteria

- [ ] `texttools/` is a folder containing `__init__.py`, `normalize.py` and `counts.py`.
- [ ] `clean_text` produces the documented whitespace-cleaning results.
- [ ] `count_words` produces the documented word counts.
- [ ] `app.py` imports and combines both functions.
- [ ] Running `python3 app.py` from the `day09` root prints the expected result.
- [ ] The supplied import check prints `Hi`.
- [ ] The learner can explain module, package and `__name__`.

## Suggested test cases

Run these checks from `~/engineering/day09`:

```bash
python3 -c 'from texttools.normalize import clean_text; print(repr(clean_text(" Hi ")))'
python3 -c 'from texttools.normalize import clean_text; print(repr(clean_text("  red   blue  red ")))'
python3 -c 'from texttools.normalize import clean_text; print(repr(clean_text("")))'
python3 -c 'from texttools.counts import count_words; print(count_words("red blue red"), count_words(""), count_words("   "))'
```

Expected logical results:

```text
'Hi'
'red blue red'
''
3 0 0
```

The exact `repr` output may show quotes; the important part is that leading/trailing spaces are gone and inner runs are collapsed.

## Common failure modes

| Symptom | Likely cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'texttools'` | Running `app.py` from the wrong directory or misspelling the folder. | `cd ~/engineering/day09`, `pwd`, `ls`; the folder and `app.py` must be siblings. |
| `ModuleNotFoundError: No module named 'normalize'` | Importing an inner module as if it were top-level. | Use `from texttools.normalize import clean_text`. |
| `ImportError: cannot import name 'clean_text'` | Function name typo or defined in the wrong file. | Check spelling and file; keep `clean_text` in `normalize.py`. |
| `clean_text` returns extra spaces | The function only strips the ends but does not collapse internal runs. | Split on whitespace and join with single spaces. |
| `count_words` returns `0` for `"red blue red"` | Splitting is missing or function returns before counting. | Check `len(text.split())`. |
| Package works without `__init__.py`, so the student omitted it | Python 3 namespace-package behaviour. | The task still requires creating `__init__.py`; do not rely on accidental behaviour. |
| `app.py` imports the wrong module | Missing `texttools.` prefix or wrong import form. | Inspect the import lines and file tree. |

## Evidence to submit

Save in your individual journey repository:

- `texttools/__init__.py`;
- `texttools/normalize.py`;
- `texttools/counts.py`;
- `app.py`;
- terminal output from `python3 app.py`;
- terminal output from the workbook import check;
- a short note explaining:
  - the difference between a module and a package;
  - why `__init__.py` is present;
  - why `app.py` must run from the `day09` root.

## Definition of done

The package imports and runs from the correct folder, both functions satisfy their contracts, and the learner can explain modules, packages, `__init__.py` and `__name__ == "__main__"`.

## Optional practice

After the core task works:

- Add `texttools/vowels.py` with a `count_vowels(text)` function from Day 4.
- Add an `if __name__ == "__main__":` demonstration inside one module.
- Try importing the package from a scratch file outside the project folder and explain why it fails or succeeds. Do not change system configuration to “fix” it.

## Mentor notes

See [Mentor notes — Days 7–12](../mentor-notes/days-07-12.md#day-9) for hints, expected output and common misconceptions.

- Ask the learner to run `pwd` before diagnosing an import error.
- Ask them to explain where `clean_text` is defined and why the import name includes `texttools.normalize`.
- Keep `__init__.py` required even though some Python 3 imports work without it.
