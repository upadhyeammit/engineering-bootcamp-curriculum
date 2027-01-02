# Lesson 16 — Virtual Environments Preview (Optional)

## Workbook alignment

- **Day:** 16
- **Block:** A — Supporting Python learning (optional preview)
- **Prerequisites:** Running Python scripts from a terminal (Days 1–6); modules and imports (Day 9).
- **Not the mandatory task:** Day 16's mandatory core task is the DSA milestone [Valid Parentheses](../../dsa/lessons/04-valid-parentheses.md). This short preview is optional supporting material.
- **Why it is short today:** The workbook scope note says pytest environment and version checks are optional reinforcement on Day 16 and belong with the Day 17 tested-project task. You will create and use the project virtual environment, install pytest and record requirements as part of the mandatory Day 17 project.

## What a virtual environment is

A **virtual environment** is a private folder of Python packages for one project. It keeps a project's packages separate from the system Python and from other projects.

Why this helps:

- One project might need one version of a package while another project needs a different version.
- Installing a package for a project does not change system Python.
- It is clear which packages the project needs.

On Fedora, Python 3 is usually started with `python3`. Inside an activated virtual environment, `python` and `python3` point to the environment's interpreter.

## Optional preview commands

You can read these now; you will create and use the environment for real on Day 17. Do not install packages globally with `sudo`.

```bash
mkdir -p ~/engineering/day17
cd ~/engineering/day17
python3 -m venv .venv
source .venv/bin/activate
```

After activation, the shell prompt commonly shows `(.venv)` at the start. Check which Python is being used:

```bash
which python
python --version
```

Inside this folder, both should show the project's virtual environment path. To leave the environment:

```bash
deactivate
```

Package installation and the project's `requirements.txt` are practised in the Day 17 lesson and lab. Do not install project packages yet.

## Rules for project environments

| Rule | Reason |
|---|---|
| Use `python -m pip` when you install project packages | It makes sure the installer belongs to the selected Python interpreter. |
| Do not use `sudo` for project packages | Project packages belong inside the project environment, not system Python. |
| Do not commit `.venv/` to Git | It is large, machine-specific and can be recreated from `requirements.txt`. |
| Add `.venv/` to `.gitignore` | Git then ignores the environment folder automatically. |
| Record dependencies in `requirements.txt` | Another person can install the same packages in a fresh environment. |

## Check your understanding

1. Why might two projects need different versions of the same package?
2. What does `source .venv/bin/activate` change in your terminal session?
3. Why is `python -m pip` recommended over just `pip`?
4. Why should `.venv/` be ignored by Git?

If any answer is unclear, bring the question to the Day 17 lesson. This preview does not block completion of Day 16; today's mandatory work is Valid Parentheses.
