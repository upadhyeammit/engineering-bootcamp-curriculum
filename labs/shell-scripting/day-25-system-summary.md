# Day 25 Lab — System Summary Script

## Purpose

Write a small read-only Bash script that prints hostname, current user, date, kernel and free disk space using variables and command substitution, then run it with `bash` and `./` and explain its exit status. This is the one mandatory core task for Day 25.

## Workbook alignment

- **Day:** 25
- **One mandatory core task:** Create `system_summary.sh` to report hostname, current user, date, kernel and free disk space; run it with `bash` and `./` and explain exit status.
- **Read first:** [Shell Scripting Lesson 01 — Variables, Arguments and Exit Status](../../subjects/shell-scripting/lessons/01-variables-arguments-and-exit-status.md)
- **Optional today:** ShellCheck if installed, a path-with-spaces test, a deliberate failure exit-status demonstration, extra command-substitution examples, daily DSA binary-tree introduction. They are not additional required deliverables.

## Starting state

You have completed Days 19–24 and can use the terminal, `chmod` on your own files, and read-only inspection commands.

## Safety boundary

- Write only inside `~/engineering/day25/`.
- Use only read-only inspection commands (`hostname`, `whoami`, `date`, `uname -r`, `df -h`).
- Use no `sudo`, no system changes and no destructive commands.
- Quote variable expansions in the script.

## Exact instructions

### 1. Create the project folder and script

```bash
mkdir -p ~/engineering/day25
cd ~/engineering/day25
```

Create `system_summary.sh` with a shebang, variables, command substitution and the five required fields. For example, your script may look similar to this (use clear labels of your own if you prefer):

```bash
#!/usr/bin/env bash

host_name=$(hostname)
current_user=$(whoami)
current_date=$(date)
kernel_version=$(uname -r)
disk_space=$(df -h / | tail -n 1)

echo "Hostname: $host_name"
echo "Current user: $current_user"
echo "Date: $current_date"
echo "Kernel: $kernel_version"
echo "Free disk space: $disk_space"
```

Requirements:

- Start with a shebang such as `#!/usr/bin/env bash`.
- Store command output in variables using `$(...)`.
- Use double quotes around variable expansions.
- Print all five fields: hostname, current user, date, kernel version and free disk space.
- Do not hardcode this machine's values; compute them when the script runs.

### 2. Run with `bash`

```bash
bash system_summary.sh
echo $?
```

The output must include all five fields, and `echo $?` must print `0`.

### 3. Make it executable and run with `./`

```bash
chmod +x system_summary.sh
ls -l system_summary.sh
./system_summary.sh
echo $?
```

Again, all five fields appear and the exit status is `0`.

### 4. Explain

Write a short explanation of:

- what each field reports and which command produces it;
- what command substitution `$(...)` does;
- why variable expansions are quoted;
- the difference between `bash system_summary.sh` and `./system_summary.sh`;
- what exit status `0` means.

## Evidence to submit

Save terminal output in `~/engineering/day25/evidence.txt` or your journey notes:

- the contents of `system_summary.sh`;
- output from `bash system_summary.sh` with `echo $?` showing `0`;
- output from `./system_summary.sh` with `echo $?` showing `0`;
- the short explanation above.

## Acceptance criteria

- [ ] The script includes a shebang and uses variables and command substitution.
- [ ] Output contains all five required fields: hostname, current user, date, kernel and free disk space.
- [ ] Both `bash system_summary.sh` and `./system_summary.sh` run from `~/engineering/day25` and produce the required information.
- [ ] The successful exit status is `0` and the learner explains it.
- [ ] Host-dependent values match the actual machine; no hardcoded expected output is required.
- [ ] No `sudo`, system changes or destructive commands are used.

## Optional practice (not required)

- Run ShellCheck on your script if it is installed.
- Copy your script to a disposable folder whose path contains a space and run it from there.
- Demonstrate a failing command and show how `$?` becomes nonzero, then return to a successful run.
- Try extra command-substitution examples.
- Complete the daily DSA binary-tree introduction.

## Mentor checkpoint

Ask the learner to predict the output fields and explain the difference between `bash system_summary.sh` and `./system_summary.sh`. Ask what `$()` does and why `$?` is `0` after a successful run. Check both outputs and the script itself.
