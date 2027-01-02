# Day 19 Lab — Filesystem Navigation

## Purpose

Practise safe filesystem navigation with `pwd`, `ls` and `cd`, using both Home-relative and absolute paths, and explain the symbols `/`, `~`, `.`, `..` and the current working directory. This is the one mandatory core task for Day 19.

## Workbook alignment

- **Day:** 19
- **One mandatory core task:** Complete a terminal filesystem navigation exercise using `pwd`, `ls`, `cd` and Home-relative paths; explain `/`, `~`, `.`, `..` and the current working directory.
- **Read first:** [Linux Lesson 01 — Filesystem Navigation](../../subjects/linux-fedora/lessons/01-filesystem-navigation.md)
- **Workbook note:** The workbook main-lab note says `~/engineering/linux/day22`. That is a stale folder name from another day; use `~/engineering/day19` instead for this lab.
- **Optional today:** `tree` (or `find` if `tree` is unavailable), copy/move/`stat`/`realpath` experiments, KDE desktop exploration, daily DSA Factorial and extra command drills. They are not additional required deliverables.

## Starting state

You have completed Days 1–18 and can open a terminal and type commands. No prior Linux navigation lesson is required.

## Safety boundary

- Work only inside the disposable `~/engineering/day19/` directory.
- Navigation from `/tmp` is allowed as a read-only exercise. Do not write there.
- Do not use `sudo`, do not change system folders, and do not run destructive commands.
- If `tree` is not installed, use `find` instead. Do not install packages for the core task.

## Exact instructions

### 1. Create a disposable practice tree

From your Home directory:

```bash
mkdir -p ~/engineering/day19/docs ~/engineering/day19/data ~/engineering/day19/notes
cd ~/engineering/day19
printf 'practice note\n' > notes/readme.txt
printf 'sample data\n' > data/sample.txt
printf 'project notes\n' > docs/notes.txt
pwd
ls
```

`pwd` should print your home path ending in `/engineering/day19`. `ls` should list the three folders.

### 2. Navigate with Home-relative paths

From Home or your practice root, move into each folder and back using `cd` and Home-relative paths:

```bash
cd ~/engineering/day19/docs
pwd
ls
cd ~/engineering/day19/data
pwd
ls
cd ..
pwd
cd ~/engineering/day19
pwd
```

Observe the output at each step. Notice that `cd ..` moves to the parent of the current folder, not the previous command.

### 3. Navigate from `/tmp` using absolute paths

The `/tmp` directory exists on Linux systems. Navigate there read-only and return using absolute paths:

```bash
cd /tmp
pwd
ls
cd "$HOME/engineering/day19"
pwd
```

`$HOME` expands to your full Home directory path (for example, `/home/your-user`), so this command uses an absolute path even though you do not need to type your username. The earlier `cd ../home` would be a relative path, so do not use it for this absolute-path exercise.

### 4. Verify the practice tree

Use `find` to list the regular files you created:

```bash
cd ~/engineering/day19
find . -maxdepth 2 -type f -print
```

Expected files include `./notes/readme.txt`, `./data/sample.txt` and `./docs/notes.txt`.

If `tree` happens to be installed you may also run `tree .` as an optional view of the same tree.

## Evidence to submit

Save in `~/engineering/day19/notes.txt` or your journey notes:

- the commands you ran and their observed output, or clear notes of what `pwd` and `ls` showed;
- confirmation that Home-relative navigation reached and returned from the practice folders;
- the absolute-path navigation from `/tmp` back to `~/engineering/day19`;
- the `find` output listing the practice files;
- a short explanation of `/`, `~`, `.`, `..` and the current working directory in your own words.

## Acceptance criteria

- [ ] The learner creates and navigates the disposable `~/engineering/day19` practice folder.
- [ ] `pwd`, `ls` and `cd` are used correctly.
- [ ] Home-relative navigation goes to and back from the specified folders.
- [ ] Navigation from `/tmp` succeeds using absolute paths.
- [ ] `find . -maxdepth 2 -type f -print` lists the expected practice files.
- [ ] The learner correctly explains `/`, `~`, `.`, `..` and the current working directory.
- [ ] No `sudo`, system-directory writes or destructive commands are used.

## Optional practice (not required)

- Run `tree ~/engineering/day19` if `tree` is installed.
- Try copying and moving small files inside your practice folder.
- Try `stat` and `realpath` on files inside your practice folder.
- Explore the KDE desktop file manager alongside the terminal.
- Complete the daily DSA Factorial practice.

## Mentor checkpoint

Ask the learner to predict `pwd` and `ls` output before each `cd`. Ask them to return to Home without leaving the practice tree and explain how they know where they are. Check the saved evidence and the five explanations. If `tree` is unavailable, confirm the learner used `find` rather than installing packages.
