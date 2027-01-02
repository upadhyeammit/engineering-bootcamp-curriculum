# Day 22 Lab — Process Inspection and Safe Termination

## Purpose

Start your own background `sleep` process, capture its PID, inspect its PID and PPID, send `SIGTERM` only to that captured PID, and confirm the process stopped. This is the one mandatory core task for Day 22.

## Workbook alignment

- **Day:** 22
- **One mandatory core task:** Start the learner's own background `sleep` process, capture its PID, inspect PID and PPID, send `SIGTERM` only to that captured PID, and confirm it stopped.
- **Read first:** [Linux Lesson 04 — Processes, PIDs and Safe SIGTERM](../../subjects/linux-fedora/lessons/04-processes-and-signals.md)
- **Optional today:** `Ctrl+Z`/`jobs`/`fg` job-control practice, extra read-only `ps` formats, daily DSA Queue using `collections.deque`. They are not additional required deliverables.

## Starting state

You have completed Days 19–21 and can run commands, navigate folders and read permission output.

## Safety boundary

- Start and stop **only** the `sleep` process you start in this lab.
- Capture its PID with `$!` and target **only** that exact PID.
- Never use broad or pattern-based termination commands: `pkill sleep`, `killall sleep`, `pkill -f sleep` and `kill $(pgrep sleep)` are prohibited because they could terminate unrelated processes.
- Never target a PID you did not start and verify.
- Use no `sudo`. Do not use `SIGKILL` as a first choice; it is explained in theory only.
- If the process remains after `SIGTERM`, wait and recheck, then ask the mentor. Do not kill unrelated processes.

## Exact instructions

### 1. Start your own background process and capture its PID

```bash
sleep 300 &
PID=$!
echo "Captured PID: $PID"
```

`$!` holds the PID of the most recently started background command. Record the captured PID number in your notes.

### 2. Inspect PID and PPID

```bash
ps -o pid,ppid,stat,cmd -p "$PID"
echo "Shell PID: $$"
```

Record the PID and PPID shown by `ps`. The PPID should match your shell's PID (if the shell launches the background process directly).

### 3. Send `SIGTERM` only to the captured PID

Before running the command, state the exact PID and the exact command:

```bash
kill -TERM "$PID"
```

Do not use any other PID and do not use broad process-name commands.

### 4. Confirm the process stopped

Wait a moment and check:

```bash
sleep 1
ps -p "$PID" -o pid,stat,cmd || echo "Process $PID is no longer running"
```

Expected: either no row for that PID from `ps`, or the fallback message confirming it is no longer running. Save the output.

## Evidence to submit

Save in `~/engineering/day22/evidence.txt` or your journey notes:

- the start command and captured PID (`$!`);
- the `ps` output showing PID and PPID;
- the exact `kill -TERM "$PID"` command (with the actual variable or number);
- the post-stop check confirming the process is gone;
- a short explanation of PID, PPID, foreground/background, `SIGTERM` versus `SIGKILL` (in theory), and why exact-PID targeting matters.

## Acceptance criteria

- [ ] The learner starts their own background `sleep` process.
- [ ] The learner captures and records its PID.
- [ ] `ps` output shows both PID and PPID.
- [ ] `SIGTERM` is sent **only** to that captured PID.
- [ ] The learner confirms the process is no longer running.
- [ ] The learner explains why exact-PID targeting matters and why broad commands are unsafe.
- [ ] No other process is targeted; no `sudo` or broad termination command is used.

## Optional practice (not required)

- Practise `Ctrl+Z`, `jobs` and `fg` with your own foreground process, and let it finish safely.
- Try extra read-only `ps` formats (for example `ps -o pid,ppid,stat,etime,cmd -p "$PID"` on a process you start).
- Complete the daily DSA Queue practice using `collections.deque`.

## Mentor checkpoint

Before the kill command, require the learner to state the exact captured PID and the command they will run. After execution, inspect the post-stop check evidence. Ask the learner to explain PID, PPID, `SIGTERM` and why broad commands such as `pkill sleep` are unsafe.
