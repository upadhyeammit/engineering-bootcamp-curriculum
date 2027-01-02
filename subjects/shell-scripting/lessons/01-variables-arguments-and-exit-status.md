# Shell Scripting Lesson 01 — Variables, Arguments and Exit Status

## Workbook alignment

- **Day:** 25
- **Block:** B — Main lab
- **Prerequisites:** Days 19–24 terminal navigation, permissions and safe read-only inspection commands.
- **Mandatory core task:** Create `system_summary.sh` to report hostname, current user, date, kernel and free disk space; run it with `bash` and `./` and explain its exit status.
- **Optional today:** ShellCheck, paths with spaces, deliberate failure exit-status demonstration, extra command-substitution examples, daily DSA binary-tree introduction. These are reinforcement only.

## Learning objectives

By the end of this lesson, I can:

- explain what a shell script is and why it starts with a shebang;
- store values in variables and quote them correctly;
- capture a command's output with command substitution;
- read positional arguments in a simple way;
- run a script with `bash` and as an executable with `./`;
- check and explain exit status using `$?`.

## New words

| Word | Plain-language meaning |
|---|---|
| Shell script | A plain text file containing shell commands executed in order. |
| Shebang | The first line `#!/usr/bin/env bash` that names the interpreter. |
| Variable | A named holder for text, such as `user_name="Asha"`. |
| Assignment | Giving a variable a value with no spaces around `=`. |
| Quoting | Wrapping a value in `"..."` so spaces and special characters stay together. |
| Command substitution | `$(command)` inserts the command's output into the script. |
| Positional argument | A value passed after the script name: `$1` is the first, `$2` the second. |
| Exit status | A number a command returns: `0` means success; nonzero means some failure. |
| `$?` | The exit status of the most recently finished command. |

## Mental model: a recipe Bash follows

A script is a list of commands. Bash reads the lines from top to bottom.

- The shebang says which interpreter runs the file.
- A variable stores a value so the value has a clear name and can be reused.
- `$(...)` runs a command and inserts its output.
- Quotes keep a value as one piece.
- When the script ends, it returns an exit status: `0` for success unless an error or explicit exit changed it.

## Variables and quoting

```bash
user_name="Asha"
echo "Current user: $user_name"
```

Important rules:

- No spaces around `=`. `user_name = "Asha"` is **not** an assignment.
- Use `$variable` or `${variable}` to read the value.
- Quote expansions inside double quotes: `"$user_name"`. This prevents spaces from splitting into separate words.

## Command substitution

```bash
kernel=$(uname -r)
echo "Kernel: $kernel"
```

The shell runs `uname -r` first, captures its stdout, and assigns it to `kernel`. The literal text `"uname -r"` would print those words instead of running the command.

Other read-only commands useful for your summary include `hostname`, `whoami`, `date` and `df -h`.

## Arguments and exit status

A script can receive arguments when run:

```bash
./greet.sh Asha
```

Inside the script, `$1` is `Asha`, `$2` is the second argument, and `$#` is the number of arguments. Day 26 uses positional arguments for the directory path.

After any command, `$?` holds its exit status:

```bash
pwd
echo $?
```

A successful command prints `0`. A failing command returns a nonzero status such as `1` or `2`. Check `$?` immediately because the next command replaces it.

## Running a script

For a script in the current folder:

```bash
bash system_summary.sh
```

This asks Bash to read the script explicitly; the execute bit is not required.

After adding owner execute permission (Day 21):

```bash
chmod +x system_summary.sh
./system_summary.sh
```

`./` means “this file in the current folder”. Without `./`, Bash may search its command path instead of running your file.

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

1. What is wrong with `host_name = $(hostname)`?
2. What does `today=$(date)` store in `today`?
3. Why should variable expansions be quoted?
4. What exit status means success?
5. What is the difference between `bash script.sh` and `./script.sh`?

## Common mistakes

| Mistake | Problem | Correction |
|---|---|---|
| Spaces around `=` | Bash treats words as commands. | Write `name="value"` with no spaces around `=`. |
| Writing `"$(hostname)"` with no assignment | Runs the command but stores nothing. | Assign it: `host_name=$(hostname)`. |
| Unquoted variable containing spaces | Splits into multiple words. | Use `"$variable"`. |
| Forgetting the shebang | The file is less clear and `./` behaviour depends on defaults. | Start with `#!/usr/bin/env bash`. |
| Running `./system_summary.sh` without execute permission | Bash reports permission denied. | `chmod +x system_summary.sh`, or run `bash system_summary.sh`. |
| Checking `$?` after another command | The status has been overwritten. | Run `echo $?` immediately after the command you want to check. |
| Hardcoding this machine's values into the script | Output would not reflect the machine where it runs. | Compute values with commands and command substitution. |

## Check your understanding

1. What does the first line of a Bash script do?
2. How do you store the output of `date` in a variable?
3. What does `"$variable"` protect against?
4. What is `$?` and what value means success?
5. Why will you show both `bash` and `./` runs in your evidence?

## Mandatory core task

Complete the [Day 25 lab](../../../labs/shell-scripting/day-25-system-summary.md).

**Deliverable:** `~/engineering/day25/system_summary.sh`, output from `bash system_summary.sh` and `./system_summary.sh`, recorded exit status `0`, and a short explanation of the fields, command substitution, quoting and exit status.

## Reflection

- What can I now do?
- Which script syntax is still unclear?
- What evidence shows that my script ran successfully both ways?
