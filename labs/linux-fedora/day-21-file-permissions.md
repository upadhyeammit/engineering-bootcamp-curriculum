# Day 21 Lab — File Permissions and Ownership

## Purpose

Demonstrate file permissions using `ls -l`, `stat` and `chmod` on disposable files, inspect ownership read-only, and observe what happens when execute permission is removed and restored. This is the one mandatory core task for Day 21.

## Workbook alignment

- **Day:** 21
- **One mandatory core task:** Demonstrate file permissions and ownership using a disposable practice directory; explain `rwx`, `700`, `640`, `600` and execute-bit changes.
- **Read first:** [Linux Lesson 03 — Permissions and Ownership](../../subjects/linux-fedora/lessons/03-permissions-and-ownership.md)
- **Workbook clarification:** The workbook task title includes ownership, while the instructions say not to change ownership or use `sudo`. Inspect owner/group read-only with `ls -l` and `stat`, and use `chmod` only on disposable learner-owned files.
- **Optional today:** Extra `chmod` combinations, directory execute-bit demonstration, daily DSA Min Stack, additional read-only owner/group inspection. They are not additional required deliverables.
- **Weekly consolidation:** Day 21 is a weekly consolidation day. The weekly review/recall routine is part of the day and is not a second deliverable.

## Starting state

You have completed Days 19–20 and can navigate folders and search files.

## Safety boundary

- Modify only files inside the disposable `~/engineering/day21/` directory.
- Use **no `sudo`** and **no `chown`**.
- Do not change ownership, system files or files outside the practice directory.
- Ownership is inspected and explained read-only.

## Exact instructions

### 1. Create the practice directory and files

```bash
mkdir -p ~/engineering/day21
cd ~/engineering/day21
printf '#!/bin/bash\necho "script runs"\n' > script.sh
printf 'private notes\n' > secret.txt
printf 'shared notes\n' > shared.txt
ls -l
```

### 2. Inspect ownership and initial permissions

Run:

```bash
ls -l script.sh secret.txt shared.txt
stat -c '%a %U %G %n' script.sh secret.txt shared.txt
```

Record the owner and group shown. They will be your own user and group; do not try to change them.

### 3. Set the required modes

```bash
chmod 700 script.sh
chmod 600 secret.txt
chmod 640 shared.txt
ls -l script.sh secret.txt shared.txt
stat -c '%a %n' script.sh secret.txt shared.txt
```

Expected mode numbers: `700`, `600`, `640`. The letter strings should be `rwx------`, `rw-------` and `rw-r-----` respectively.

### 4. Demonstrate execute permission

The script file has owner execute permission, so from its folder:

```bash
./script.sh
```

Expected output: `script runs`.

Now remove the execute bit:

```bash
chmod 600 script.sh
ls -l script.sh
./script.sh
```

Expected: `./script.sh` fails with `Permission denied`. The file still exists; the permission is missing.

Restore the execute bit:

```bash
chmod 700 script.sh
ls -l script.sh
./script.sh
```

Expected: the script runs again.

### 5. Confirm cleanup boundary

Only the three disposable files in `~/engineering/day21` should have been changed. Do not modify anything else.

## Evidence to submit

Save in `~/engineering/day21/evidence.txt` or your journey notes:

- the `ls -l` and `stat` output before and after the mode changes;
- confirmation that the modes are `700` (script), `600` (`secret.txt`) and `640` (`shared.txt`);
- the successful script run, the `Permission denied` observation after `chmod 600 script.sh`, and the successful run after restoring `chmod 700 script.sh`;
- a short explanation of owner/group/other, `rwx`, `700`, `640`, `600` and why removing execute permission blocks execution.

## Acceptance criteria

- [ ] `script.sh` is executable for the owner only (`700`).
- [ ] `secret.txt` is `600`.
- [ ] `shared.txt` is `640`.
- [ ] Output shows the mode strings and numeric modes.
- [ ] Removing the execute bit prevents execution, and restoring it allows execution.
- [ ] The learner explains owner/group/other permissions and the numeric modes in their own words.
- [ ] Ownership was inspected read-only; no `sudo`, `chown`, system file or non-practice file changes occurred.

## Optional practice (not required)

- Experiment with extra `chmod` combinations on files inside `~/engineering/day21`.
- Demonstrate why a directory needs execute permission to enter it, using a disposable subfolder inside `~/engineering/day21`.
- Complete the daily DSA Min Stack practice.
- Inspect owner/group of a few read-only system files with `ls -l` and explain what you see, without changing them.

## Mentor checkpoint

Ask the learner to translate the `ls -l` mode strings to numeric modes and predict execution before and after `chmod`. Verify the `Permission denied` observation, the restored mode and the explanation. Confirm the weekly review routine is done as review, not as an extra deliverable.
