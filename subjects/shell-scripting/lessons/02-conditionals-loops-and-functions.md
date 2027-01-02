# Shell Scripting Lesson 02 — Conditionals, Loops and Functions

## Workbook alignment

- **Day:** 26
- **Block:** B — Main lab
- **Prerequisites:** Day 25 variables, command substitution and exit status; Day 20 `find`; Day 21 executable permissions.
- **Mandatory core task:** Build `backup_check.sh` that accepts a directory path, validates it, counts regular files recursively, reports files larger than 1 MiB (or `None`), handles spaces in paths, exits `0` for a valid directory and nonzero for invalid input.
- **Optional today:** ShellCheck, extra summary formatting, additional path-case variations, daily DSA tree traversals. These are reinforcement only.

## Learning objectives

By the end of this lesson, I can:

- check positional arguments and directory paths with `if` tests;
- quote variables so paths containing spaces stay together;
- use `find` inside a script to count regular files recursively and find files over 1 MiB;
- use shell arithmetic and loops where helpful;
- write a small function for a repeated action such as a usage message;
- return meaningful exit statuses with `exit`.

## New words

| Word | Plain-language meaning |
|---|---|
| Test | A condition such as “is this a directory?” used by `if`. |
| `[ ... ]` | The shell test command; spaces around the brackets are required. |
| `-z "text"` | True when the text has zero length (for example, empty argument). |
| `-d "path"` | True when path exists and is a directory. |
| `-f "path"` | True when path exists and is a regular file. |
| `for` loop | Repeats commands for each item in a list. |
| Function | A named block of shell commands that can be called later. |
| `exit N` | End the script with exit status `N`. |
| Recursive search | Search includes files in nested subdirectories. |
| `-size +1M` | A `find` test for files larger than 1 MiB. |

## 1. Conditions and validation order

Start by checking whether the required argument exists, then whether it is a directory:

```bash
if [ -z "$1" ]; then
    echo "Usage: $0 DIRECTORY" >&2
    exit 1
fi

if [ ! -d "$1" ]; then
    echo "Error: not an existing directory: $1" >&2
    exit 1
fi
```

Key details:

- `"$1"` is quoted so a path with spaces remains one argument.
- `[ -z "$1" ]` checks for a missing/empty first argument.
- `[ ! -d "$1" ]` checks that the argument is **not** an existing directory. This also rejects a nonexistent path and a regular file.
- `>&2` sends error messages to stderr.
- `exit 1` returns a nonzero status. Any nonzero value signals failure; use one clear value consistently.

## 2. Counting regular files recursively

`find` searches a directory and all nested subdirectories by default. To count regular files under a validated directory:

```bash
file_count=$(find "$1" -type f | wc -l)
```

- `find "$1" -type f` prints each regular file path, one per line.
- `wc -l` counts lines, giving the number of regular files.
- Quoting `"$1"` is essential for paths containing spaces.

## 3. Listing files larger than 1 MiB

```bash
large_files=$(find "$1" -type f -size +1M)
```

`-size +1M` means greater than 1 MiB. If `large_files` is empty, print `None`; otherwise print each path on its own line. Remember that shell command substitution strips trailing newlines but keeps internal newlines, and quoting `"$large_files"` keeps the whole result together.

## 4. Functions

A function groups repeated lines:

```bash
usage() {
    echo "Usage: $0 DIRECTORY" >&2
}
```

Call it by name: `usage`. A usage function is good structure for clear error messages; it is not a separate deliverable.

## 5. Required output contract

For a valid directory, the script must exit `0` and print:

```text
Regular files: <count>
Files larger than 1 MiB:
<one path per matching file, or the single line None>
```

Invalid input (missing argument, nonexistent path, or a regular file instead of a directory) must print a clear error/usage message to stderr and exit nonzero. File order in the large-file list is not important; the set of paths and count must be correct.

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

1. Which test checks that an argument is missing?
2. Why does `[ -d "$1" ]` need spaces inside and around the brackets?
3. Why are quotes around `"$1"` important for `"space dir"`?
4. What does `find "$1" -type f | wc -l` count?
5. What should the script print when no file is larger than 1 MiB?

## Common mistakes

| Mistake | Problem | Correction |
|---|---|---|
| Using `$1` without quotes | Paths with spaces split into multiple words. | Use `"$1"` everywhere. |
| No spaces around `[` or `]` | Bash tries to run a command named `[`. | Write `if [ -d "$1" ]; then`. |
| Checking only nonexistent paths | A regular file path is not a directory. | Use `[ ! -d "$1" ]` to reject both. |
| Returning `0` after an error message | Caller thinks the script succeeded. | `exit 1` after error/usage. |
| Counting all entries including directories | Count becomes wrong. | Use `find "$1" -type f`. |
| Limiting search to the top level by accident | Nested regular files are missed. | Let `find "$1" -type f` search recursively. |
| Forgetting `None` | Output has an empty heading when no large files exist. | Print `None` explicitly. |
| Testing against `$HOME`, `/` or `/etc` | Unpredictable and unsafe. | Test only disposable fixture directories. |

## Check your understanding

1. How does the script check whether an argument was supplied?
2. How does it reject a nonexistent path and a regular file?
3. What does the recursive `find` count include?
4. How does the script report “no files over 1 MiB”?
5. Which exit status means a valid run? Which means invalid input?

## Mandatory core task

Complete the [Day 26 lab](../../../labs/shell-scripting/day-26-backup-check.md) using only disposable local fixture directories.

**Deliverable:** `~/engineering/day26/backup_check.sh`, generated disposable test fixtures, and saved test output showing the recursive count, large-file list/`None`, space-path handling and exit statuses for valid and invalid inputs.

## Reflection

- What can I now do?
- Which validation or quoting detail is still unclear?
- What evidence shows that my script meets every contract case?
