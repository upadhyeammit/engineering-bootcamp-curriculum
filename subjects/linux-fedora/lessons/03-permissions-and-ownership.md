# Linux Lesson 03 — Permissions and Ownership

## Workbook alignment

- **Day:** 21
- **Block:** B — Main lab
- **Prerequisites:** Days 19–20 paths, files and terminal commands.
- **Mandatory core task:** Demonstrate Linux file permissions and ownership using a disposable practice directory and files; use `ls -l` and `chmod`, explain read/write/execute permissions, `700`, `640` and `600`, and observe the effect of removing an execute bit.
- **Optional today:** Extra `chmod` combinations, directory execute-bit demonstration, daily DSA Min Stack, additional read-only owner/group inspection. These are reinforcement only.

## Learning objectives

By the end of this lesson, I can:

- read permission and ownership fields in `ls -l` output;
- explain read, write and execute permission for owner, group and others;
- convert numeric modes `700`, `640` and `600` into permission letters;
- use `chmod` on disposable files;
- explain why removing execute permission causes `Permission denied`;
- state why ownership is inspected read-only in this task.

## New words

| Word | Plain-language meaning |
|---|---|
| Permission | A rule about who may read, write or execute a file. |
| Owner | The user who owns a file. |
| Group | A named collection of users attached to a file. |
| Other | Users who are neither the owner nor in the group. |
| `r` (read) | Permission to read file contents or list a directory. |
| `w` (write) | Permission to change file contents or create/remove entries in a directory. |
| `x` (execute) | Permission to run a file as a program or enter a directory. |
| Mode | The permission pattern such as `rwxr-----` or numeric `700`. |
| `chmod` | Change mode: change permissions on an existing file. |
| `chown` | Change owner; **not used** in this lab. |
| `Permission denied` | The operating system refused an operation because permission was missing. |

## Mental model: three groups of three

`ls -l` shows a permission string with ten characters. The first character is the file type (`-` for a regular file). The next nine are three groups of three:

```text
-rwxr-----  1 asha developers  ...  script.sh
 ^^^ ^^^ ^^^
 owner group other
```

Each group has the order **read, write, execute** (`rwx`). A dash `-` means “not allowed”.

Numeric modes use one digit per group:

| Permission | Value |
|---|---:|
| read `r` | 4 |
| write `w` | 2 |
| execute `x` | 1 |
| none `-` | 0 |

Add the values in each group:

| Mode | Owner | Group | Other |
|---|---|---|---|
| `700` | `rwx` (4+2+1 = 7) | `---` (0) | `---` (0) |
| `640` | `rw-` (4+2 = 6) | `r--` (4) | `---` (0) |
| `600` | `rw-` (4+2 = 6) | `---` (0) | `---` (0) |

So `700` means only the owner can read, write and execute.

## Ownership versus permission

Every file has an **owner** and a **group**. In this task you **inspect** those fields so you can read the full `ls -l` line and explain them. You do **not** change ownership: no `chown`, no `sudo`, and no changes to system files.

You only change permissions with `chmod` on files you create in your disposable practice folder.

## Demonstration

Create a harmless disposable file in a temporary practice folder:

```bash
mkdir -p ~/engineering/day21/demo
cd ~/engineering/day21/demo
printf 'private note\n' > note.txt
ls -l note.txt
chmod 600 note.txt
ls -l note.txt
stat -c '%a %n' note.txt
```

The exact owner, group and date differ by machine; focus on the permission characters and mode number.

To make a small script executable and then remove that permission:

```bash
printf '#!/bin/bash\necho hi\n' > hello.sh
chmod 700 hello.sh
./hello.sh
chmod 600 hello.sh
./hello.sh
```

The second `./hello.sh` should produce `Permission denied` because the execute bit is gone. Restore it with `chmod 700 hello.sh`.

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

1. Translate `rwxr-xr-x` and `rw-r-----` into numeric modes.
2. Translate `700`, `640` and `600` into letter permissions.
3. Predict what `ls -l` shows before and after `chmod 600 file`.
4. Explain why removing `x` from a script prevents running it with `./script.sh`.

## Common mistakes

| Mistake | What happens | Correction |
|---|---|---|
| Using `chmod` on a system file | You could break tools or be refused permission. | Use only your disposable Day 21 files. |
| Using `sudo` or `chown` | Changes ownership/system state and is outside this task. | Inspect ownership read-only; change only permissions with `chmod` on your own files. |
| Reading mode digits left to right incorrectly | Confuses owner/group/other. | Three groups: owner, group, other. |
| Forgetting `./` when running a script | Bash searches paths for a command name instead of the current file. | Run `./script.sh` from its folder. |
| Thinking `Permission denied` means the file is missing | The file exists but permission is missing. | Check `ls -l`; restore the execute bit with `chmod 700 script.sh`. |
| Changing several files or modes at once | Makes observation unclear. | Change one file/mode at a time and observe after each change. |

## Check your understanding

1. What do the three `rwx` groups in `ls -l` represent?
2. What numeric mode gives the owner read/write/execute and nobody else anything?
3. What is the difference between `600` and `640`?
4. Why did `./script.sh` fail after removing the execute bit?
5. Why does this task inspect ownership without running `chown`?

## Mandatory core task

Complete the [Day 21 lab](../../../labs/linux-fedora/day-21-file-permissions.md) in a disposable practice directory.

**Deliverable:** Three practice files, saved `ls -l`/`stat`/`chmod` output, the `Permission denied` observation, restored execute permission, and a short explanation of ownership, `rwx`, `700`, `640` and `600`.

## Reflection

- What can I now do?
- Which permission concept is still unclear?
- What evidence shows that I can explain and demonstrate permissions safely?
