# Lesson 18 — Ruff and PEP 8 Preview (Optional)

## Workbook alignment

- **Day:** 18
- **Block:** A — Supporting Python learning (optional preview)
- **Prerequisites:** Writing Python functions and modules (Days 7–17); running commands in the project folder.
- **Not the mandatory task:** Day 18's mandatory core task is the DSA milestone [Maximum Average Subarray I](../../dsa/lessons/05-maximum-average-subarray.md). The workbook scope note says compileall and Ruff checks are optional Python engineering reinforcement.
- **Gate note:** Gate G3 asks you to explain how Ruff can help maintain code quality. You do not need to complete a Ruff exercise or produce a lint-clean project to pass the gate.

## Why code style matters

Readable code is easier to review, debug and change. Python has a widely used style guide called **PEP 8**. It recommends consistent indentation, naming and spacing.

Style is not the same as correctness:

- A **style issue** makes code harder to read or inconsistent with community conventions, such as using `MyVariable` when functions and variables should use `snake_case`.
- A **correctness bug** makes the program produce the wrong result or crash, such as dividing by zero or returning the wrong value.

Clean formatting does not prove a program works. Tests and reasoning are still required.

## What Ruff does

**Ruff** is a fast Python linter and formatter. It can:

- check code for common style and quality issues (`ruff check .`);
- point to the file and line of each issue;
- sometimes fix safe issues automatically;
- format code to a consistent style (`ruff format .`).

Ruff helps a team maintain code quality by catching small problems early, keeping style consistent and freeing reviewers to focus on correctness and design. It does not replace tests, code review or understanding your own code.

## Optional preview commands

Ruff is a third-party tool; install it inside your Day 17 project's virtual environment if you try it. Do not install it globally with `sudo`.

```bash
cd ~/engineering/day17/calculator-project
source .venv/bin/activate
python -m pip install ruff
ruff check .
ruff format .
ruff check .
```

Read each diagnostic before applying a fix. `ruff check --fix .` can fix safe issues, but you should still read the diff and understand what changed. `ruff format .` changes layout only, not program logic.

The workbook also mentions `python -m compileall .` as optional reinforcement. It compiles Python files to bytecode; it catches syntax errors but does not check logic or style.

## PEP 8 basics to recognise

You do not need to memorise the full PEP 8 document. Recognise these common conventions:

- four spaces per indentation level;
- function and variable names in `snake_case`;
- class names in `CamelCase`;
- spaces around operators such as `=`, `+` and `-`;
- two blank lines between top-level function definitions;
- no unused imports or unused variables.

## Check your understanding

1. What is the difference between a style issue and a correctness bug? Give one example of each.
2. How can Ruff help maintain code quality?
3. Why does a clean `ruff check .` run not prove that the code works?
4. Why should you read a diagnostic before applying an automatic fix?

You do not need to submit a Ruff exercise. Today's mandatory work is Maximum Average Subarray I.
