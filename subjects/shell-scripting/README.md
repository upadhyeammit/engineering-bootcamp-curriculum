# Shell Scripting

## Learning goal

Automate small, repeatable tasks with readable and safe shell scripts.

## Suggested progression

1. What a shell script is.
2. Shebang and executable permissions.
3. Variables and quoting.
4. Positional arguments.
5. Exit status and conditional execution.
6. Conditions.
7. Loops.
8. Functions.
9. Reading files and processing text.
10. Basic validation and error handling.

## Day lessons

- [Lesson 01 — Variables, Arguments and Exit Status](lessons/01-variables-arguments-and-exit-status.md) — Day 25
- [Lesson 02 — Conditionals, Loops and Functions](lessons/02-conditionals-loops-and-functions.md) — Day 26

The matching task labs are in the [Shell Scripting labs index](../../labs/shell-scripting/README.md).

## Practice principles

- Quote variables unless intentional word splitting is required.
- Validate arguments before using them.
- Prefer clear variable and function names.
- Check command exit statuses.
- Explain which files a script may create or modify.
- Test with harmless sample data first.

## Safety

Do not write scripts that delete, overwrite, or modify system files as beginner exercises. Avoid running scripts with `sudo` unless a mentor has reviewed them.

## Evidence

Keep scripts, sample input, expected output, and a short explanation in the learner's journey repository.
