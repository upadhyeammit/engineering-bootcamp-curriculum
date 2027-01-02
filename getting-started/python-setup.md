# Python Setup on Fedora

## Purpose

Verify that Python is ready for the first days of the bootcamp. This guide checks the existing installation; it does not ask learners to change system packages or create a virtual environment before that topic is taught.

## 1. Check Python

Open Konsole and run:

~~~bash
python3 --version
~~~

A Python 3 version should be displayed. If the command is unavailable, stop and ask the mentor to check the workstation. Do not install packages with sudo as part of this beginner setup.

## 2. Create a practice folder

~~~bash
mkdir -p ~/engineering/python-check
cd ~/engineering/python-check
~~~

The tilde (~) means the learner's home directory.

**Folder note:** `~/engineering/python-check` is only a preliminary setup-check folder for `hello.py`. It is not where daily tasks are submitted. For each bootcamp day, create and use the folder named in that day's lab, normally `~/engineering/dayNN` (for example, `~/engineering/day01`). Save required deliverables and evidence in your individual journey repository as instructed.

## 3. Create and run a Python file

Open the folder in VS Code or use a terminal editor. Create a file named hello.py with:

~~~python
print("Python is ready")
~~~

Run it:

~~~bash
python3 hello.py
~~~

Expected output:

~~~text
Python is ready
~~~

## Scope boundary

Use the system's existing Python 3 installation for the first lessons. Virtual environments and dependency installation are introduced later in the workbook; do not add them to Day 1–6 setup.

## Common issues

- If python3 is missing, stop and ask the mentor.
- If the file is not found, check the current directory with pwd and list files with ls.
- If the file does not run, check its name and spelling before changing system settings.
- Do not use sudo or modify system Python.

## Ready check

- [ ] python3 --version works.
- [ ] A small .py file can be created.
- [ ] python3 hello.py runs and prints the expected line.
