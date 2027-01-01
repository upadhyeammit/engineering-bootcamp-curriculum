# Python Setup on Fedora

## Purpose

Prepare a safe, simple Python environment for the first days of the bootcamp. This guide verifies the existing installation first; it does not ask learners to change system packages.

## 1. Check Python

Open Konsole and run:

~~~bash
python3 --version
~~~

A Python 3 version should be displayed. Also check that the venv module is available:

~~~bash
python3 -m venv --help
~~~

If either command is unavailable, stop and ask the mentor to check the workstation. Do not install packages with sudo as part of this beginner setup.

## 2. Create a practice folder

~~~bash
mkdir -p ~/engineering/python-check
cd ~/engineering/python-check
~~~

The tilde (~) means the learner's home directory.

## 3. Create and activate a virtual environment

~~~bash
python3 -m venv .venv
source .venv/bin/activate
~~~

When it is active, the terminal prompt usually shows (.venv). Check which Python is being used:

~~~bash
which python
python --version
~~~

The path should point inside the .venv folder.

## 4. Run a tiny check

~~~bash
python -c "print('Python is ready')"
~~~

Expected output:

~~~text
Python is ready
~~~

Deactivate the environment:

~~~bash
deactivate
~~~

The first three days do not require third-party packages. Day 17 introduces pytest and dependency recording in more detail.

## Common issues

- If python3 is missing, stop and ask the mentor.
- If activation is not visible in the prompt, check whether the source command completed.
- If which python points outside .venv after activation, ask the mentor before proceeding.
- Do not use sudo or modify system Python.

## Ready check

- [ ] python3 --version works.
- [ ] A virtual environment can be created.
- [ ] The environment can be activated and deactivated.
- [ ] A one-line Python command runs.
