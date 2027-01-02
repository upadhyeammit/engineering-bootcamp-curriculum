# JupyterLab Setup and Usage

## What JupyterLab is for

JupyterLab lets a learner combine explanatory text, code, and the output of running that code in one notebook. It is especially useful for guided Python lessons, small experiments, and visualising intermediate steps.

It is not a replacement for normal Python files. Use `.py` files for reusable programs, command-line tools, and interview-style solutions.

## Create a project environment

From the learner's practice directory:

```bash
mkdir -p ~/engineering-practice/notebooks
cd ~/engineering-practice
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install jupyterlab
```

**Folder note:** `~/engineering-practice/notebooks` is for guided notebook exploration. It is separate from the daily task folders such as `~/engineering/day01` and `~/engineering/day02`. Complete mandatory tasks in the normal `.py` files and folders named by each day's lab; save the required deliverables and evidence in the individual journey repository. Do not treat notebook exercises as extra mandatory submissions.

## Start JupyterLab

```bash
jupyter lab
```

JupyterLab normally opens in a browser. Keep the terminal running while using it. Stop the server with Ctrl+C in that terminal when finished.

## Notebook structure

A beginner lesson notebook should usually contain:

1. Title and learning objective.
2. A short explanation in Markdown.
3. A prediction question.
4. A small demonstration cell.
5. A guided modification.
6. An independent exercise.
7. A reflection prompt.

Keep notebooks focused on one concept or a small group of closely related ideas.

## Good notebook habits

- Run cells in order when learning a new topic.
- Restart the kernel and run all cells to check that the notebook works from a clean state.
- Keep outputs small and readable.
- Explain important code in Markdown.
- Do not store passwords, tokens, or private information in notebooks.
- Commit notebooks only when they contain useful learning evidence; avoid committing huge generated outputs.

## When to use a Python file instead

Move the solution into a `.py` file when it should be run as a normal program, reused by another program, tested independently, or submitted as an algorithm exercise.
