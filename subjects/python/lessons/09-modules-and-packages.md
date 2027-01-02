# Lesson 09 — Modules, Imports and Packages

## Workbook alignment

- **Day:** 9
- **Block:** A — Learn and explain; B — Main lab
- **Prerequisites:** Functions and return values (Day 7); function arguments and scope (Day 8); running Python from a project folder (Days 1–6).
- **Mandatory core task:** Create a small `texttools` package with `normalize.py`, `counts.py` and an `app.py` that imports and combines both functions.
- **Optional today:** The daily DSA problem (word frequency), the Fedora file-search lab and extra import experiments. They are not additional required deliverables.

## Learning objectives

By the end of this lesson, I can:

- explain what a module is;
- import a module or part of a module in different ways;
- explain why running a script from the correct folder matters;
- explain what `if __name__ == "__main__":` does;
- describe what a package is and why `__init__.py` is used in this course;
- create and use a small package with separate files for separate jobs.

## New words

| Word | Plain-language meaning |
|---|---|
| Module | A `.py` file that contains Python code which can be imported. |
| Import | Ask Python to load code from another module or package. |
| Package | A folder of related modules treated as one importable unit. |
| `__init__.py` | The file that marks a folder as a regular Python package. |
| `__name__` | A special variable Python sets for each module. |
| Module search path | The places Python looks when resolving an import. |
| Main program | The script a learner runs directly with `python3 script.py`. |

## Why modules and packages?

As programs grow, one long file becomes hard to read. Modules let you put related code in separate files:

- one file for text cleaning;
- one file for counting words;
- one file for running the small demonstration.

A package groups related modules in one folder. This is how larger Python projects stay organised.

## 1. A file is a module

Create two files in the same folder:

```python
# greetings.py
def hello(name):
    return "Hello, " + name

def goodbye(name):
    return "Goodbye, " + name
```

```python
# use_greetings.py
import greetings

print(greetings.hello("Asha"))
print(greetings.goodbye("Ravi"))
```

Run from the folder containing both files:

```bash
python3 use_greetings.py
```

Expected output:

```text
Hello, Asha
Goodbye, Ravi
```

`import greetings` loads `greetings.py`. Functions inside it are accessed as `greetings.hello` and `greetings.goodbye`.

## 2. Import forms

These forms are common:

```python
import greetings
print(greetings.hello("Asha"))
```

```python
from greetings import hello
print(hello("Asha"))
```

```python
from greetings import hello, goodbye
print(hello("Asha"))
print(goodbye("Ravi"))
```

```python
import greetings as g
print(g.hello("Asha"))
```

Each form has the same goal. The `from ... import ...` form brings selected names into the current file directly. The `as` form gives the module a shorter local name.

For this lesson, keep imports simple and explicit. Do not use `from module import *` because it hides where names came from.

## 3. Why the folder matters

Python looks for modules in places that include the current project and the standard library. If you run a script from the wrong folder, Python may not find your module.

Suppose your project looks like this:

```text
day09/
├── app.py
└── texttools/
    ├── __init__.py
    ├── normalize.py
    └── counts.py
```

Run from inside `day09`:

```bash
cd ~/engineering/day09
python3 app.py
```

If you accidentally run `python3 app.py` from your home directory while the file is in `day09`, the shell will say the file does not exist. If you copy the script elsewhere and run it, Python may raise `ModuleNotFoundError` because the package is not beside it.

Useful checks:

```bash
pwd
ls
```

Check that your current folder contains the file or package you are trying to use.

## 4. `if __name__ == "__main__":`

A module can be both imported and run directly. Python sets `__name__` differently in those two situations:

- when the file is run directly, `__name__` is `"__main__"`;
- when the file is imported, `__name__` is the module's name.

```python
# greet.py
def greet(name):
    return "Hello, " + name

print("Loading greet.py")

if __name__ == "__main__":
    print(greet("Asha"))
```

Predict what happens when you run:

```bash
python3 greet.py
```

Output:

```text
Loading greet.py
Hello, Asha
```

Now create `other.py` beside it:

```python
# other.py
from greet import greet

print(greet("Ravi"))
```

Run `python3 other.py`. Output:

```text
Loading greet.py
Hello, Ravi
```

The code inside the `if __name__ == "__main__":` block does **not** run when `greet` is imported. The top-level `print("Loading greet.py")` still runs because it is outside the block.

Put demonstration or test code inside the `if __name__ == "__main__":` block when you do not want it to run on import. Put reusable definitions at the top level.

## 5. Packages

A package is a folder containing related modules and an `__init__.py` file.

```text
greetings/
├── __init__.py
├── hello.py
└── farewell.py
```

```python
# greetings/hello.py
def hello(name):
    return "Hello, " + name
```

```python
# greetings/farewell.py
def goodbye(name):
    return "Goodbye, " + name
```

```python
# app.py
from greetings.hello import hello
from greetings.farewell import goodbye

print(hello("Asha"))
print(goodbye("Ravi"))
```

Run `python3 app.py` from the folder that contains both `app.py` and the `greetings/` folder.

Expected output:

```text
Hello, Asha
Goodbye, Ravi
```

The `__init__.py` file can be empty or contain a short docstring. It marks the folder as a regular package in the style used in this course. Some Python versions can import folders without it, but the task requires it so the package structure is explicit.

## 6. Predict

Predict the output of each program before running it.

```python
# tools.py
print("tools loaded")

def square(number):
    return number * number

if __name__ == "__main__":
    print(square(4))
```

Run `python3 tools.py`:

```text
tools loaded
16
```

Run this separate file:

```python
# use_tools.py
from tools import square

print(square(5))
```

Expected output:

```text
tools loaded
25
```

Why does `16` not appear? The `if` condition is false when `tools` is imported.

## Guided practice

This is short practice, not a second required submission.

1. Create a temporary folder with `hello.py` containing `def hello(name): return "Hello, " + name`.
2. Create `run.py` beside it and import `hello` using `from hello import hello`.
3. Run `python3 run.py` from that folder and print `hello("Learner")`.
4. Move `run.py` one folder down and run it again. Read the `ModuleNotFoundError`. Explain what changed.
5. Add `if __name__ == "__main__":` around a demo print in `hello.py` and check what happens when you import it.

## Mandatory core task — `texttools` package

Create a project folder `~/engineering/day09` with this structure:

```text
day09/
├── app.py
└── texttools/
    ├── __init__.py
    ├── normalize.py
    └── counts.py
```

Required files and responsibilities:

- `texttools/__init__.py` — marks the folder as a package.
- `texttools/normalize.py` — defines `clean_text(text)`.
- `texttools/counts.py` — defines `count_words(text)`.
- `app.py` at the `day09` root — imports both functions, combines them and prints a readable result.

### Function contracts

`clean_text(text)`:

- takes one string;
- removes extra spaces at the beginning and end;
- replaces runs of spaces with one space;
- returns the cleaned string;
- examples:
  - `clean_text(" Hi ")` returns `"Hi"`
  - `clean_text("  red   blue  red ")` returns `"red blue red"`
  - `clean_text("")` returns `""`

`count_words(text)`:

- takes one string;
- counts words separated by whitespace;
- returns an integer;
- examples:
  - `count_words("red blue red")` returns `3`
  - `count_words("a   b")` returns `2`
  - `count_words("")` returns `0`

The exact lab instructions and verification commands are in [Day 9 — Texttools Package](../../../labs/python-foundations/day-09-texttools-package.md).

## Debugging guidance

| Error or symptom | Likely cause | What to check |
|---|---|---|
| `ModuleNotFoundError: No module named 'texttools'` | You ran `app.py` from the wrong folder, or the package folder is misspelt. | Run `pwd` and `ls`; run from the folder that contains `texttools/` and `app.py`. |
| `ModuleNotFoundError: No module named 'normalize'` | You tried to import the inner module as if it were top-level. | Use `from texttools.normalize import clean_text`. |
| `ImportError: cannot import name 'clean_text'` | The function name is misspelt or defined in the wrong file. | Check `normalize.py` spelling and location. |
| Changes to a module do not appear | You edited or imported a different file. | Check the path in `ls` and the file you opened in your editor. |
| Demo output appears during import | Demonstration code is outside the `if __name__ == "__main__":` block. | Indent demo code under the guard or move it to `app.py`. |
| `SyntaxError` on the `if` line | `__name__` or `"__main__"` is misspelt. | Use two underscores on each side: `__name__ == "__main__"`. |

## Common mistakes

- Saving the package as a file `texttools.py` instead of a folder `texttools/`.
- Forgetting `__init__.py`.
- Running `python3 app.py` from `~/engineering` instead of `~/engineering/day09`.
- Writing `import texttools.normalize` and then calling `clean_text` without the module prefix.
- Putting demo code outside the `if __name__ == "__main__":` guard.
- Using `from module import *`.
- Editing a copy of `app.py` in another folder and wondering why imports fail.

## Expected evidence

Save in your individual journey repository:

- the complete `texttools/` package;
- `app.py`;
- terminal output from running `app.py`;
- terminal output from the import check in the lab;
- a short note explaining the difference between a module and a package and what `if __name__ == "__main__":` does.

## Completion criteria

- [ ] `texttools` is a folder containing `__init__.py`, `normalize.py` and `counts.py`.
- [ ] `normalize.py` defines `clean_text`.
- [ ] `counts.py` defines `count_words`.
- [ ] `app.py` imports and combines both functions.
- [ ] `python3 app.py` runs from the `day09` root and prints the expected results.
- [ ] The direct import check from the workbook works.
- [ ] I can explain module, package and `if __name__ == "__main__":`.

## Optional practice

Only after the core task works:

- Add another module to `texttools`, for example `vowels.py` with a `count_vowels(text)` function from Day 4.
- Make `app.py` demonstrate two different sample strings.
- Explain which file Python loads first when `app.py` runs.

## Good to know

- The standard library is a collection of modules included with Python, such as `csv`, `json`, `math` and `sys`.
- Packages can contain subpackages later, but today's task needs only one level.
- A module can be run directly or imported; the `if __name__ == "__main__":` guard helps keep those uses separate.

## Explore later

- Installing third-party packages with `pip` and virtual environments (Day 17).
- Package metadata and installable projects.
- Relative imports inside larger packages.

## Check your understanding

1. What is a module?
2. What is the difference between `import texttools.normalize` and `from texttools.normalize import clean_text`?
3. Why is `__init__.py` created in the package folder?
4. Why does running `app.py` from the correct folder matter?
5. What is the value of `__name__` when a file is run directly?
6. What is the value of `__name__` when a file is imported?
7. Why should demonstration code be inside the `if __name__ == "__main__":` block?
