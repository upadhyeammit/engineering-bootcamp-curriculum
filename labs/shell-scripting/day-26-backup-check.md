# Day 26 Lab — Directory Backup Check Script

## Purpose

Build `backup_check.sh` to validate a directory argument, count regular files recursively, list files larger than 1 MiB or print `None`, handle paths with spaces, and return correct exit statuses. This is the one mandatory core task for Day 26.

## Workbook alignment

- **Day:** 26
- **One mandatory core task:** Build `backup_check.sh` following the explicit output/exit contract below, and test it only with disposable local fixture directories.
- **Read first:** [Shell Scripting Lesson 02 — Conditionals, Loops and Functions](../../subjects/shell-scripting/lessons/02-conditionals-loops-and-functions.md)
- **Prerequisites:** Days 19–25, including `find`, executable permissions, variables and exit status.
- **Optional today:** ShellCheck if installed, extra formatting, additional path-case variations, daily DSA tree traversals. They are not additional required deliverables.

## Safety boundary

- Write only `backup_check.sh` and disposable test files inside `~/engineering/day26/`.
- Use no `sudo`.
- Never pass the real home directory, `/`, `/etc`, `/usr`, `/var` or any other real user/system directory as a test target.
- Quote every path expansion.
- The script only inspects the supplied directory; it does not delete, move or modify files.

## Explicit `backup_check.sh` contract

The script must:

1. Accept a single directory path as an argument (`$1`).
2. If the argument is missing, or the path does not exist or is not a directory, print a clear error/usage message to **stderr** and exit **nonzero**. This includes missing argument, nonexistent path and a regular file passed as the path.
3. For a valid directory:
   - count all regular files recursively under that directory;
   - list all regular files recursively whose size is larger than 1 MiB (`find "$dir" -type f` and `find "$dir" -type f -size +1M` are the expected tools; hidden files and nested directories are included);
   - exit `0`.
4. For a valid directory, print:
   - the exact line `Regular files: <count>`;
   - the exact heading `Files larger than 1 MiB:`;
   - then each qualifying file path one per line; if no files exceed 1 MiB, print the single line `None` after the heading.
5. File order in the large-file list is not required; the set of paths and the count must be correct.
6. Handle directory paths and file paths containing spaces correctly with quoting. Paths with spaces must not be split into extra arguments or list entries.

Example valid output shape (for a tree with 4 regular files and 2 large files):

```text
Regular files: 4
Files larger than 1 MiB:
/tmp/example/large1.bin
/tmp/example/nested/large2.bin
```

Example output when there are 2 small files and none are large:

```text
Regular files: 2
Files larger than 1 MiB:
None
```

## Exact instructions

### 1. Create the script

```bash
mkdir -p ~/engineering/day26
cd ~/engineering/day26
```

Write `backup_check.sh` with:

- a shebang (for example `#!/usr/bin/env bash`);
- an optional usage-message function (good structure, not a separate deliverable);
- an argument check for missing input;
- a directory check that rejects nonexistent paths and regular files, printing the error to stderr with `>&2` and exiting nonzero;
- recursive file counting with `find "$dir" -type f`;
- recursive large-file discovery with `find "$dir" -type f -size +1M`;
- correct quoting for paths with spaces;
- explicit `exit 0` on a valid run.

Make it executable:

```bash
chmod +x backup_check.sh
```

### 2. Create deterministic disposable fixtures

Create fixtures **only** under `~/engineering/day26/disposable-fixtures/`. Use sparse files via `truncate` so no large binaries are needed.

```bash
cd ~/engineering/day26
mkdir -p disposable-fixtures/valid_tree/nested \
         disposable-fixtures/no_large/nested \
         disposable-fixtures/empty_dir \
         "disposable-fixtures/space dir"

truncate -s 512K disposable-fixtures/valid_tree/small.txt
truncate -s 2M   disposable-fixtures/valid_tree/large1.bin
truncate -s 1K   disposable-fixtures/valid_tree/nested/small2.txt
truncate -s 2M   disposable-fixtures/valid_tree/nested/large2.bin

truncate -s 1K disposable-fixtures/no_large/a.txt
truncate -s 1K disposable-fixtures/no_large/nested/b.txt

truncate -s 1K "disposable-fixtures/space dir/small note.txt"
truncate -s 2M "disposable-fixtures/space dir/large file.bin"

truncate -s 1K disposable-fixtures/not_a_directory.txt
```

### 3. Run the five required test groups

For each test, record the command, output and exit status (`echo $?`).

| # | Command | Expected result |
|---:|---|---|
| 1 | `./backup_check.sh disposable-fixtures/valid_tree` | exit `0`; `Regular files: 4`; large-file set is exactly `disposable-fixtures/valid_tree/large1.bin` and `disposable-fixtures/valid_tree/nested/large2.bin` |
| 2 | `./backup_check.sh disposable-fixtures/no_large` | exit `0`; `Regular files: 2`; after heading prints `None` |
| 3 | `./backup_check.sh disposable-fixtures/empty_dir` | exit `0`; `Regular files: 0`; after heading prints `None` |
| 4 | `./backup_check.sh "disposable-fixtures/space dir"` | exit `0`; `Regular files: 2`; large-file list contains intact path ending `space dir/large file.bin` |
| 5 | `./backup_check.sh` (missing arg); `./backup_check.sh missing-path`; `./backup_check.sh disposable-fixtures/not_a_directory.txt` | each exits nonzero with a clear error/usage message on stderr and no valid-directory summary |

> Note: `find` with `-size +1M` treats `M` as MiB in GNU `find`. A 2 MiB file qualifies; the 512 KiB and 1 KiB files do not.

## Evidence to submit

Save in `~/engineering/day26/evidence.txt` or your journey notes:

- the source of `backup_check.sh`;
- the fixture-creation commands you ran (inside `disposable-fixtures/`);
- saved command output and exit statuses for all five test groups;
- a short explanation of the argument checks, directory checks, recursion, quoting, function usage and exit codes.

## Acceptance criteria

- [ ] Missing argument exits nonzero with a clear error/usage message to stderr.
- [ ] Nonexistent path exits nonzero with a clear error/usage message to stderr.
- [ ] Regular file passed as the path exits nonzero with a clear error/usage message to stderr.
- [ ] Valid directory exits `0`.
- [ ] `Regular files: <count>` reports the recursive regular-file count.
- [ ] `Files larger than 1 MiB:` is printed, followed by each qualifying path or the single line `None`.
- [ ] Paths containing spaces are handled correctly and paths are not split.
- [ ] All tests use disposable fixture directories created under `~/engineering/day26/disposable-fixtures/`; no real home or system directory is used as a target.
- [ ] The script does not delete, move or modify files and uses no `sudo`.

## Optional practice (not required)

- Run ShellCheck if installed.
- Add a small header or summary formatting that does not change the required contract lines.
- Try additional path-case variations inside `disposable-fixtures/` (for example a nested folder with spaces).
- Complete the daily DSA tree-traversal practice.

## Mentor checkpoint

Before each test, ask the learner to predict the regular-file count and whether `None` or which paths will print. After running, ask them to explain recursion, quoting, conditionals, functions and exit codes. Verify all five required test groups and confirm no real user/system directory was used as a test target.
