# Linux Lesson 04 — Processes, PIDs and Safe SIGTERM

## Workbook alignment

- **Day:** 22
- **Block:** B — Main lab
- **Prerequisites:** Days 19–21 terminal navigation and safe command practice.
- **Mandatory core task:** Start the learner's own background `sleep` process, capture its PID, inspect PID and PPID, send `SIGTERM` only to that captured PID, and confirm it has stopped.
- **Optional today:** `Ctrl+Z`/`jobs`/`fg` job-control practice, extra read-only `ps` formats, daily DSA Queue using `collections.deque`. These are reinforcement only.

## Learning objectives

By the end of this lesson, I can:

- explain what a process is and what a PID and PPID identify;
- start a harmless background process from my shell;
- capture its PID with `$!`;
- inspect a process with `ps`;
- explain foreground and background jobs;
- send `SIGTERM` to only my own captured PID and verify it exited;
- explain why broad commands such as `pkill sleep` are unsafe.

## New words

| Word | Plain-language meaning |
|---|---|
| Process | A running program with its own memory and identity. |
| PID | Process ID: the unique number for a running process. |
| PPID | Parent Process ID: the PID of the process that started this one. |
| Shell process | The program interpreting my terminal commands; it is often the parent of processes I start. |
| Foreground | Running in the terminal and occupying the prompt until finished. |
| Background | Running while the terminal prompt remains available. |
| `&` | Put the command before it into the background. |
| `$!` | Bash variable holding the PID of the most recent background command. |
| Signal | A short message sent to a process, such as a request to stop. |
| `SIGTERM` | A polite termination request that lets a process clean up and exit. |
| `SIGKILL` | A forced kill that cannot be caught; used only as a last resort. |
| `ps` | Process status: show information about running processes. |
| `kill` | Send a signal to a process by PID. |

## Mental model: a labelled running program

When Bash starts `sleep 300`, the operating system gives that running program a PID. Its PPID is the PID of the shell that launched it. In this lab the shell is usually its parent.

- `sleep 300` in the foreground waits 300 seconds; the prompt is blocked.
- `sleep 300 &` runs in the background; Bash prints a job number and PID and returns the prompt.
- `$!` stores that background PID so you can refer to it safely.
- `kill -TERM "$PID"` sends `SIGTERM` to exactly that process.

A PID can be reused by the operating system later, so act immediately and keep your recorded PID. Never guess a PID.

## Safe command pattern

Use your own disposable test process only:

```bash
sleep 300 &
PID=$!
echo "Captured PID: $PID"
ps -o pid,ppid,stat,cmd -p "$PID"
```

`ps -o` chooses columns: `pid`, `ppid`, `stat` (state) and `cmd` (command). Compare the PPID shown with your shell's PID, which you can display with:

```bash
echo "Shell PID: $$"
```

When you are ready, send `SIGTERM` only to the captured PID:

```bash
kill -TERM "$PID"
sleep 1
ps -p "$PID" -o pid,stat,cmd
```

The final `ps` should show no row for that PID. You can make the result explicit:

```bash
ps -p "$PID" -o pid,stat,cmd || echo "Process $PID is no longer running"
```

## Why broad termination commands are prohibited

Commands such as `pkill sleep`, `killall sleep`, `pkill -f sleep` or `kill $(pgrep sleep)` target processes by name or pattern. Other people or other parts of the system may also be running `sleep`. Those commands could terminate unrelated processes.

In this programme, **you terminate only the exact PID of a process you started yourself**.

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

1. What is the difference between a PID and a PPID?
2. If `sleep 300 &` returns PID `4821`, what command sends `SIGTERM` only to it?
3. Why is `pkill sleep` unsafe?
4. What should you check after sending `SIGTERM`?
5. What does the `&` at the end of a command do?

## Common mistakes

| Mistake | Problem | Correction |
|---|---|---|
| Running `pkill sleep` or `killall sleep` | Could stop unrelated processes. | Capture `$!` and kill only `"$PID"`. |
| Forgetting to save `$!` immediately | The variable may later refer to a different background command. | Assign `PID=$!` on the next line. |
| Quoting mistakes or targeting a guessed PID | Could signal the wrong process. | Use the exact recorded variable: `kill -TERM "$PID"`. |
| Not checking whether the process exited | You cannot prove the stop worked. | Run `ps -p "$PID"` after a short wait. |
| Starting with `kill -9` | Skips normal cleanup. | Use `SIGTERM` first; understand `SIGKILL` only in theory. |
| Starting a random process to inspect | You should only inspect/stop your own disposable process. | Use your own `sleep` started in this lab. |

## Check your understanding

1. What does `ps` show?
2. What does `$!` contain?
3. What is the difference between foreground and background?
4. What is the difference between `SIGTERM` and `SIGKILL`?
5. Why must the signal target an exact captured PID rather than a process name?

## Mandatory core task

Complete the [Day 22 lab](../../../labs/linux-fedora/day-22-process-inspection.md) using only your own background `sleep` process.

**Deliverable:** Saved evidence showing your background start command, captured PID, `ps` output with PID and PPID, the exact `SIGTERM` command sent to that PID, and post-stop confirmation that it exited. Include a short explanation.

## Reflection

- What can I now do?
- Why is exact-PID targeting safer than name-based killing?
- What evidence shows that my process stopped?
