# Gate G4 — Linux + Bash

**When:** Day 28  
**Workbook gate:** G4 — Linux + Bash  
**Evidence:** Script, test outputs and Linux notes  
**Rule:** This gate checks the mandatory core outcomes of Days 19–28 only. Optional exercises, optional supporting activities and non-milestone daily DSA practice must not be required.

## Purpose

Use this gate to review whether the learner can:

- navigate the filesystem safely with `pwd`, `ls` and `cd`, using Home-relative and absolute paths;
- search with a `find`/`grep` pipeline and explain each stage;
- inspect ownership and demonstrate permissions on disposable files, including execute-bit behaviour;
- inspect processes and safely stop only their own captured PID with `SIGTERM`;
- implement the mandatory DSA milestones: build/print a linked list (Day 23) and compute maximum binary-tree depth with recursive DFS (Day 27);
- inspect a running service and logs read-only, respecting journal permission boundaries;
- write and run `system_summary.sh` and explain exit status;
- write and test `backup_check.sh` against its output/exit contract using disposable fixtures;
- inspect local networking state read-only with `ip addr`, `ip route` and `ip neigh`;
- connect these core tasks into one coherent body of evidence.

This is an evidence review and oral explanation, not a new coding assignment. Use the artifacts the learner already completed for the daily core tasks. Do not ask for a second implementation of a task or require optional work.

## Workbook pass criteria

> Linux + Bash checkpoint: shell report handles valid, missing, empty and space-containing paths; permissions, process and service/log concepts are explained.

The workbook names the gate **Linux + Bash**, with evidence **Script, test outputs and Linux notes**.

## Required Gate G4 evidence

| Evidence area | Day(s) | Observable evidence to inspect |
|---|---:|---|
| Filesystem navigation | 19 | Saved commands/output showing Home-relative and absolute navigation, `find` verification, and explanation of `/`, `~`, `.`, `..` and working directory |
| Find/grep pipeline | 20 | Saved commands/output showing expected matches in the supplied fixture, stage-by-stage pipeline explanation, and unchanged source files |
| Permissions and ownership | 21 | Disposable practice files, `ls -l`/`stat`/`chmod` outputs, permission-denied observation, and explanation of `rwx`, `700`, `640`, `600` |
| Process inspection and safe stop | 22 | Evidence of learner-started background `sleep`, captured PID, PID/PPID inspection, `SIGTERM` sent only to that PID, post-stop confirmation and safe-process explanation |
| Linked-list DSA milestone | 23 | `linked_list.py` with simple `Node(value, next)`, traversal/print output for `0`, `1` and `3` nodes, and explanation of head/next/end |
| Service and log inspection | 24 | Read-only `systemctl` status evidence, read-only `journalctl` output or exact permission-denied message, and service/permission-boundary explanation |
| Bash system summary | 25 | `system_summary.sh`, outputs from both `bash` and `./`, successful exit status, required fields and explanation |
| Bash directory validation script | 26 | `backup_check.sh`, recursive count and large-file/`None` output, space-path handling, and exit statuses for valid, missing, nonexistent and non-directory inputs |
| Binary-tree DSA milestone | 27 | `max_depth.py` with simple nodes and recursive DFS, results for empty (`0`), single-node (`1`), balanced and skewed trees, and explanation of base case and maximum |
| Fedora networking inspection | 28 | Captured read-only `ip addr`, `ip route` and `ip neigh` output/notes identifying interface, private IP and default gateway when present, plus neighbour information or recorded empty result; if private IPv4/default route is unavailable, exact output and mentor-confirmed environment limitation |

### Workbook discrepancy — Day 28 networking evidence

The workbook Gate G4 evidence list summarises Days 19–28 core evidence but omits Day 28 networking even though Day 28 has a mandatory core task. This gate **requires Day 28 networking evidence**: the learner must show the `ip addr`, `ip route` and `ip neigh` inspection evidence described above. Ping and `tracepath` remain optional. Recommend a separate workbook update to add Day 28 networking inspection explicitly to Gate G4's mandatory evidence list; do not modify the workbook as part of this implementation.

## Explicitly not required

Do **not** require any of the following for Gate G4:

- non-milestone daily DSA tasks or practice submissions (Factorial, memoised Fibonacci, Min Stack, Queue with `deque`, Reverse Linked List, binary-tree introduction, tree traversals, graph representation);
- optional Fedora system/package/DNF inspection, package-version or transaction-ID checks, or `tree` installation/removal;
- optional `awk`/`sed` marks report or synthetic `marks.txt` extension;
- optional `ping` by IP/hostname, packet-loss comparison or `tracepath`;
- Day 19 `tree`/copy/move/`stat`/`realpath` extras; Day 20 count comparisons, separate stdout/stderr redirection, `sort`/`uniq`/report-file extras; Day 21 extra mode experiments; Day 22 `Ctrl+Z`/`jobs`/`fg` or extra `ps` formats; Day 24 extra journal filters; Day 25 ShellCheck, space tests or failure-exit demos; Day 26 ShellCheck or formatting extras;
- `sudo`, ownership changes, adding the learner to `systemd-journal`, service state changes, network changes or any other privilege escalation/bypass;
- every example or extension in a lesson, or a new coding task created just for the gate.

The mandatory DSA milestones included by Day 28 are Days 4, 8, 11, 16, 18, 23 and 27. Earlier milestone artifacts may be spot-checked if not already reviewed at an earlier gate; do not re-teach them at Gate G4.

## Suggested gate process

Allow a calm, individual conversation. Estimate 45–60 minutes; this is an assessment checkpoint, not a race. Both learners should be assessed separately. Gather artifacts before the conversation so the meeting is spent demonstrating and explaining, not searching folders.

### 1. Evidence check

Ask the learner to show their Day 19–28 artifacts and saved outputs. Confirm the work is their own and can be run. If a required artifact is missing, record the gap and continue with the remaining checks. Do not silently mark the gate passed.

### 2. Filesystem navigation and search (Days 19–20)

Check the saved evidence or ask the learner to demonstrate read-only:

- Day 19: Home-relative and absolute navigation and the explanation of `/`, `~`, `.`, `..` and working directory. If a practice tree still exists, verify the expected files with `find`.
- Day 20: the learner shows their `find`/`grep` pipeline against the copied fixture and identifies the four `ERROR` matches:
  - `logs/app.log:3`
  - `logs/app.log:5`
  - `logs/worker.log:2`
  - `logs/worker.log:5`
  Confirm they explain `find`, the pipe and `grep`, and that `notes/practice-notes.txt` is not a log file.

Ask: “What travels through the pipe?” and “What does each stage change?”

### 3. Permissions and ownership (Day 21)

Inspect the learner's disposable practice files or outputs:

- `script.sh` at `700`, `secret.txt` at `600`, `shared.txt` at `640`;
- `ls -l` mode strings and numeric modes;
- the `Permission denied` observation after removing execute permission and the successful run after restoring it;
- explanation of owner/group/other, `rwx` and numeric modes.

Ask why ownership is inspected read-only and why `chown` is not used. Do not require extra mode experiments.

### 4. Process inspection and safe termination (Day 22)

Inspect the learner's saved evidence:

- background `sleep` start and captured PID;
- `ps` output showing PID and PPID;
- `SIGTERM` sent only to the captured PID;
- post-stop check confirming exit;
- explanation of PID, PPID, `SIGTERM` and why broad commands such as `pkill sleep` are unsafe.

If the process is still runnable in the session, you may ask the learner to repeat the start/capture/status/stop sequence safely. Verify they use only their captured PID. Do not accept broad termination commands.

### 5. Linked-list DSA milestone (Day 23)

Run `~/engineering/day23/linked_list.py` or inspect outputs for:

- zero nodes: no values, no error;
- one node: one value once;
- three nodes: all three in order, stopping at `None`.

Check the implementation uses a simple `Node(value, next)` structure with no type hints, dataclasses, unnecessary abstractions or advanced class design. Ask the learner to explain head, next and the end-of-list condition. Do not require Fedora/DNF work.

### 6. Services, logs and journal permissions (Day 24)

Inspect the learner's evidence:

- read-only `systemctl status` output showing the `Active:` state;
- read-only `journalctl` attempt(s) without `sudo`;
- relevant log lines, a recorded “no entries” observation with command, or the exact permission-denied message;
- explanation of service state and journal permission boundary.

Ask what the `Active:` line means and what the learner would do if logs are restricted. Confirm no `sudo`, group change, service state change or configuration change occurred. Do not require specific log content.

### 7. Bash system summary (Day 25)

Ask the learner to show `~/engineering/day25/system_summary.sh` and run from that folder:

```bash
bash system_summary.sh
echo $?
./system_summary.sh
echo $?
```

Check both runs succeed with exit status `0` and show hostname, current user, date, kernel and free disk space. Ask what `$()` does, why quoting matters and the difference between the two invocation methods. Do not require ShellCheck or space-path/failure demos.

### 8. Bash backup check script (Day 26)

Ask the learner to show `~/engineering/day26/backup_check.sh` and its saved test evidence for the required test groups. Verify the contract:

- missing argument → nonzero exit with clear error/usage on stderr;
- nonexistent path → nonzero exit with clear error/usage on stderr;
- regular file passed as path → nonzero exit with clear error/usage on stderr;
- valid directory → exit `0`, `Regular files: <count>`, `Files larger than 1 MiB:` followed by qualifying paths or `None`;
- space-containing path handled correctly;
- recursive regular-file counting and `-size +1M` large-file selection.

The deterministic fixture expectations recorded for learner testing are:

| Fixture | Regular files | Files > 1 MiB | Exit |
|---|---:|---|---:|
| `valid_tree/` (4 files, 2 over 1 MiB including one nested) | 4 | `large1.bin`, `nested/large2.bin` | 0 |
| `no_large/` (2 small files) | 2 | `None` | 0 |
| `empty_dir/` | 0 | `None` | 0 |
| `space dir/` (2 files, 1 over 1 MiB) | 2 | intact path ending `space dir/large file.bin` | 0 |
| missing argument / nonexistent path / regular file | — | — | nonzero |

Confirm tests used only disposable fixture directories under the learner's Day 26 folder, never the real home directory or system directories. Ask the learner to explain quoting, the directory test, recursion and exit codes.

### 9. Maximum Depth of Binary Tree DSA milestone (Day 27)

Run `~/engineering/day27/max_depth.py` or inspect outputs for:

- empty tree `None` → `0`;
- single node → `1`;
- balanced seven-node tree → `3`;
- skewed four-node chain → `4`.

Check that the implementation uses recursive DFS with a simple node structure, no type hints, dataclasses, advanced frameworks or unnecessary abstractions. Ask the learner to explain the base case and how `1 + max(left_depth, right_depth)` finds the depth. Do not require `awk`/`sed`.

### 10. Networking inspection (Day 28)

Inspect the learner's saved evidence for all three commands:

- `ip addr` — identify an interface and private IPv4 address when present; if none is present, record the exact output;
- `ip route` — identify the default route/gateway when present; if none is present, record the exact output;
- `ip neigh` — report entries or an explicitly recorded empty result and show the command.

If the private IPv4 address or default route is absent, ask the mentor to confirm the intended network connection. Accept the documented environmental limitation only when the output is recorded and the mentor confirms that the missing field is not caused by an avoidable connection/setup issue. Do not ask the learner to change network configuration or use `sudo`.

Ask what each command shows and what `ip route`/`ip neigh` show that `ip addr` alone does not. Confirm no `sudo`, network configuration change or service change occurred. Ping and `tracepath` are optional and must not be required.

## Mastery scale and exit criteria

Record **Proceed**, **Proceed with revision**, or **Pause and reinforce** for each learner using the programme mastery scale.

To proceed, the learner must:

1. Present the required evidence above for Days 19–28, including the mandatory DSA milestones (Days 23 and 27) and the required Day 28 networking evidence.
2. Demonstrate `backup_check.sh` meeting the recursive count, large-file/`None`, space-path and exit-code contract, and `system_summary.sh` running via both `bash` and `./` with correct fields and explained exit status.
3. Explain permissions/ownership, safe process inspection and exact-PID `SIGTERM`, service/log inspection and journal permission boundaries, read-only networking fields, linked-list traversal and recursive tree depth in their own words.
4. Show safe working habits: no `sudo`, no broad process termination, no service/network/system configuration changes and no real user/system directories used as Day 26 test targets.
5. Complete the observed gate conversation or record a specific gap and next practice step. Missing required evidence is recorded, not silently passed; optional practice is recorded separately and never required.

Use this recording template in the learner's private journey workspace:

```text
Learner:
Date:
Gate: G4 — Linux + Bash

Required evidence present:
- Day 19 filesystem navigation:
- Day 20 find/grep pipeline:
- Day 21 permissions and ownership:
- Day 22 process inspection and safe stop:
- Day 23 linked-list milestone:
- Day 24 service/log inspection and journal boundary:
- Day 25 system_summary.sh:
- Day 26 backup_check.sh contract tests:
- Day 27 binary-tree milestone:
- Day 28 ip addr/ip route/ip neigh evidence:

Explanations (in learner's own words):
Safety habits observed:
Missing/gap recorded:
Next practice step:
Outcome: Proceed / Proceed with revision / Pause and reinforce
```

## Validation boundary

Do not claim learner validation, Fedora workstation validation or gate completion unless it was actually performed with the learner. Live `systemctl`/`journalctl`, permission behaviour, process evidence, networking output and the observed gate conversation remain pending until run on the learner's workstation. Optional practice is never required for a pass.
