# Linux Lesson 01 — Filesystem Navigation

## Workbook alignment

- **Day:** 19
- **Block:** B — Main lab
- **Prerequisites:** Days 1–18 Fedora orientation; ability to open a terminal and type commands.
- **Mandatory core task:** Complete a filesystem navigation exercise using `pwd`, `ls`, `cd` and Home-relative paths; explain `/`, `~`, `.`, `..` and the current working directory.
- **Optional today:** `tree`, extra copy/move/`stat`/`realpath` experiments, KDE desktop exploration, daily DSA Factorial and extra command drills. These are reinforcement only.

## Learning objectives

By the end of this lesson, I can:

- explain the difference between the desktop and the shell;
- read and use absolute and relative paths;
- use `pwd`, `ls` and `cd` to move around the filesystem;
- explain `/`, `~`, `.`, `..` and the current working directory;
- return safely to my practice folder without changing system files.

## New words

| Word | Plain-language meaning |
|---|---|
| Terminal | The window where I type commands and read their output. |
| Shell | The program that reads my commands and asks Fedora to run them. |
| KDE | The graphical desktop environment with windows, menus and icons. |
| Filesystem | The organisation of folders and files on the computer. |
| Current working directory | The folder I am currently “standing in” in the terminal. |
| Absolute path | A path that starts at `/` and gives the full location, such as `/home/asha/engineering/day19`. |
| Relative path | A path interpreted from the current working directory, such as `docs` or `../data`. |
| Home directory | My personal folder, written as `~`. |
| Root directory | The top of the filesystem tree, written as `/`. |
| `.` | The current directory. |
| `..` | The parent directory, one level up. |
| Hidden file | A file whose name starts with `.`; `ls` does not show it unless asked with `-a`. |

## Mental model: standing in a folder

Think of the filesystem as a tree of folders. The terminal has a “you are here” marker called the **current working directory**.

- `pwd` means **print working directory**: “Where am I?”
- `ls` means **list**: “What is in this folder?”
- `cd` means **change directory**: “Move me to this folder.”

The symbols are shortcuts:

- `/` is the root of the whole tree.
- `~` is my home directory, for example `/home/asha`.
- `.` is the folder I am in now.
- `..` is the folder one level above me.

An absolute path always starts from `/`. A relative path starts from where I am now. Both can point to the same folder:

```bash
cd ~/engineering/day19/data
cd /home/asha/engineering/day19/data
```

The second command depends on the actual username; `~` avoids needing to type it.

## Demonstration

Suppose the terminal starts in my home directory:

```bash
pwd
```

A sample result is:

```text
/home/asha
```

Now move into a practice folder using a Home-relative path:

```bash
cd ~/engineering/day19
pwd
ls
```

`pwd` now shows `/home/asha/engineering/day19`. `ls` lists the folders and files directly inside it.

Move into a subfolder and back:

```bash
cd docs
pwd
ls
cd ..
pwd
```

`cd docs` goes down one level. `cd ..` goes up one level. Notice that `..` means “parent of where I am now”, not “previous command”.

To see hidden files as well as ordinary entries:

```bash
ls -la
```

The `-a` option means “all”, including hidden files whose names begin with a dot.

To return Home from anywhere:

```bash
cd ~
pwd
```

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

1. Run `pwd` and say aloud what folder you are in.
2. Run `ls` and point to one folder name.
3. Run `cd ~/engineering` (create it with `mkdir -p ~/engineering` if needed), then `pwd`.
4. Explain in one sentence why `/` and `~` are not the same.
5. Explain what `cd ..` would do from `~/engineering`.

## Common mistakes

| Mistake | What happens | Correction |
|---|---|---|
| Typing just `cd` when trying to go to a specific folder | Bash takes you to your Home directory. | Use `cd ~/engineering/day19` to be explicit. |
| Using spaces in folder names without quoting | Bash treats the parts as separate arguments. | Quote the path: `cd "folder with spaces"`. |
| Assuming `pwd` shows the prompt text | The prompt may be shortened or styled by the shell. | Run `pwd` to see the full current path. |
| Using `cd ..` several times and losing track | You may move outside your practice area. | Run `pwd` after moving; return with `cd ~/engineering/day19`. |
| Looking for hidden files with plain `ls` | Files beginning with `.` are not listed. | Use `ls -la`. |
| Confusing desktop icons with the shell | KDE shows the desktop; the shell reads typed commands. | Use the terminal for the lab commands. |

## Check your understanding

1. What does `pwd` print?
2. What is the difference between `/` and `~`?
3. What do `.` and `..` mean?
4. If you are in `~/engineering/day19/docs`, what does `cd ../data` do?
5. Why should you run `pwd` after moving to a new folder?

## Mandatory core task

Complete the [Day 19 lab](../../../labs/linux-fedora/day-19-filesystem-navigation.md) in a disposable practice directory.

**Deliverable:** Saved commands and observed output or notes showing navigation to and from the specified folders, `find` verification, and an explanation of `/`, `~`, `.`, `..` and the current working directory.

## Reflection

- What can I now do?
- Which path symbol is still unclear?
- What evidence shows that I can navigate independently?
