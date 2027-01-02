# Linux Lesson 05 — Services, Logs and journald Permissions

## Workbook alignment

- **Day:** 24
- **Block:** B — Main lab
- **Prerequisites:** Days 19–22 safe terminal and process inspection habits.
- **Mandatory core task:** Inspect a running service and its logs using read-only `systemctl` and `journalctl` commands without changing service configuration; start with `journalctl` without `sudo` and record any permission-denied message.
- **Optional today:** Extra read-only journal filters, discussion of start/stop/restart/enable/disable concepts without running them, daily DSA Reverse Linked List. These are reinforcement only.

## Learning objectives

By the end of this lesson, I can:

- explain what a systemd service is and what a service's active state means;
- use read-only `systemctl` commands to inspect a running service;
- use read-only `journalctl` commands to inspect boot and unit logs;
- explain why logs may be restricted and how to record a permission-denied message;
- respect journal permission boundaries without `sudo`, group changes or service changes.

## New words

| Word | Plain-language meaning |
|---|---|
| Service | A background system program managed by systemd, such as a network manager. |
| systemd | The service manager on Fedora that starts and tracks system services. |
| Unit | A named thing systemd manages, such as `NetworkManager.service`. |
| Active state | Whether a service is running, stopped, failed or activating. |
| `systemctl` | The command for inspecting and managing systemd units. |
| Journal | The systemd logging system that stores service and boot messages. |
| `journalctl` | The command for reading journal entries. |
| Permission denied | The operating system refused access because your user lacks permission. |
| `systemd-journal` | A group that may grant extra journal read access; this lab does not change group membership. |

## Mental model: status and history

A running service has a **current state** and a **history of log messages**.

- `systemctl status` answers: “Is this service active, and what does systemd currently know about it?”
- `journalctl` answers: “What recent messages were logged for the boot or for this unit?”

Both commands can be used **read-only**. You do not need to start, stop, restart, enable or disable anything to inspect them.

## Read-only commands for this lesson

Use `--no-pager` so output prints directly instead of opening a pager that waits for `q`:

```bash
systemctl status NetworkManager --no-pager
systemctl list-units --type=service --state=running --no-pager
journalctl -b -p warning --no-pager
journalctl -u NetworkManager -n 30 --no-pager
```

Read the options as plain English:

| Option | Meaning |
|---|---|
| `status UNIT` | Show current status details for a unit. |
| `list-units --type=service --state=running` | List service units currently running. |
| `journalctl -b` | Show messages from the current boot. |
| `-p warning` | Show warning priority and more severe entries. |
| `-u UNIT` | Show messages for one unit. |
| `-n 30` | Show the most recent 30 entries. |
| `--no-pager` | Print directly to the terminal. |

If `NetworkManager` is absent or inactive on a particular workstation, choose another safe running service from the read-only running-units list and record why you chose it. Do not start or enable it.

## Journal permission boundaries

On some systems, reading the full system journal is restricted for ordinary users. If a `journalctl` command returns a permission-denied message:

1. Copy the exact error message into your notes.
2. Explain that the system journal requires extra permission on this machine.
3. Continue with any other permitted read-only command or record the limitation.

Do **not** fix the situation by:

- using `sudo`;
- adding your user to `systemd-journal`;
- changing service state or system configuration;
- editing unit files or journal settings.

Understanding that a permission boundary exists — and documenting it honestly — is part of the learning objective.

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

1. Which column or line in `systemctl status` tells you whether the service is active?
2. What does `journalctl -u NetworkManager -n 30` show compared with `journalctl -b -p warning`?
3. If `journalctl` says “Permission denied”, what should you record and what should you **not** do?
4. Why is `systemctl status` safe for this task while `systemctl stop` is not allowed?
5. Why must `NetworkManager` not be stopped as an experiment?

## Common mistakes

| Mistake | Problem | Correction |
|---|---|---|
| Running `journalctl` with `sudo` | Bypasses the permission boundary and is prohibited. | Run without `sudo`; record any permission error. |
| Adding your user to `systemd-journal` | Changes system access outside the task. | Do not change groups; document restrictions. |
| Running `systemctl stop` or `restart` to “test” status | Changes service state and could disconnect the machine. | Use read-only `status` and `list-units` only. |
| Using `--no-pager` omission and thinking the terminal is stuck | A pager waits for navigation/quit keys. | Press `q` if needed or use `--no-pager`. |
| Treating “no warnings found” as failure | A clean journal is a valid observation. | Record the fact and show the command used. |
| Guessing log messages instead of recording commands | Evidence cannot be verified. | Save exact commands and observed output/limitation. |

## Check your understanding

1. What does `systemctl status` tell you about a service?
2. What does `-u` do in `journalctl`? What does `-b` mean?
3. Why is it important to start `journalctl` without `sudo`?
4. What should you do if system logs are restricted?
5. Which service changes are prohibited in this lab?

## Mandatory core task

Complete the [Day 24 lab](../../../labs/linux-fedora/day-24-service-logs.md) using read-only inspection commands only.

**Deliverable:** Saved service status, relevant boot/service log lines where permitted, or the exact permission-denied message if restricted, plus a plain-language explanation of the service state, log evidence/limitation and journal permission boundary.

## Reflection

- What can I now do?
- Why might log access be restricted on a shared machine?
- What evidence shows I respected the permission boundary?
