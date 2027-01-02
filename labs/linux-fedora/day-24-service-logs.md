# Day 24 Lab — Services, Logs and Journal Permissions

## Purpose

Inspect a running systemd service and its logs using read-only `systemctl` and `journalctl` commands, without `sudo`, and record any permission-denied message to understand journal permission boundaries. This is the one mandatory core task for Day 24.

## Workbook alignment

- **Day:** 24
- **One mandatory core task:** Inspect a running service and its logs using read-only `systemctl` and `journalctl` commands, starting with `journalctl` without `sudo`, and record any permission-denied message.
- **Read first:** [Linux Lesson 05 — Services, Logs and journald Permissions](../../subjects/linux-fedora/lessons/05-services-and-logs.md)
- **Workbook clarification:** The workbook acceptance asks for relevant log lines. If system journal access is restricted, record the exact permission-denied message and explain the boundary. Do not bypass it.
- **Optional today:** Extra read-only journal filters, discussion of start/stop/restart/enable/disable concepts without running them, daily DSA Reverse Linked List. They are not additional required deliverables.

## Starting state

You have completed Days 19–22 and are comfortable with read-only inspection and process safety.

## Safety boundary

- Use **read-only** commands only.
- Do **not** use `sudo`.
- Do **not** add the learner to the `systemd-journal` group.
- Do **not** change service state: no `start`, `stop`, `restart`, `enable` or `disable`.
- Do **not** edit unit files, journal settings or other system configuration to bypass permissions.
- Do **not** stop `NetworkManager` or any boot-critical service.
- If `NetworkManager` is absent or inactive on your machine, choose another safe running service from the read-only list and record why. Do not start or enable it.

## Exact instructions

### 1. Inspect a running service's status

Start with:

```bash
systemctl status NetworkManager --no-pager
```

Read the `Active:` line. Record whether it shows `active (running)` or another state.

If `NetworkManager` is not present or not running, list running services read-only:

```bash
systemctl list-units --type=service --state=running --no-pager
```

Choose a safe running service visible in that list (for example a service that is not network-critical) and run `systemctl status <service> --no-pager`. Record why you chose it.

### 2. Attempt read-only journal inspection without `sudo`

Run the two journal commands **without `sudo`**:

```bash
journalctl -b -p warning --no-pager
journalctl -u NetworkManager -n 30 --no-pager
```

(If you chose a different service, use its unit name in the second command.)

For each command, one of these outcomes occurs:

- **Entries are printed:** keep the relevant lines in your evidence and note what they show. If there are no matching warning entries, record that no warning entries were present and show the command you ran.
- **Permission is denied:** copy the **exact** permission-denied message into your notes. Explain that the system journal is restricted on this machine and that recording the boundary is the correct outcome.

Do not rerun with `sudo`, do not change group membership, and do not change services or configuration to get more output.

### 3. Explain the state and the boundary

Write a short plain-language explanation covering:

- the service's `Active:` state and what it means;
- what the journal commands showed, or the exact permission-denied message and what boundary it reveals;
- why lowering the permission boundary is not part of this task.

## Evidence to submit

Save in `~/engineering/day24/evidence.txt` or your journey notes:

- the command and output showing service status (the `Active:` line);
- the read-only `journalctl` commands attempted without `sudo`;
- relevant log lines where permitted, or the exact permission-denied message where restricted; if permitted but no warning entries appeared, record that and show the command;
- a short explanation of the service state, log evidence/limitation and journal permission boundary.

## Acceptance criteria

- [ ] Capture a running service's active state.
- [ ] Attempt read-only boot/service journal inspection without `sudo`.
- [ ] Record any permission-denied message exactly and explain the boundary if system logs are restricted; otherwise capture relevant log lines or record that no warning/error entries were present and show the command used.
- [ ] Explain what the status and log entries or limitation indicate.
- [ ] No service state or system configuration changes occur; no `sudo`, no group addition, no service start/stop/restart/enable/disable, no unit/config edit.

## Optional practice (not required)

- Try extra read-only journal filters (for example `journalctl -n 20 --no-pager`) without `sudo`.
- Discuss in your own words what `start`, `stop`, `restart`, `enable` and `disable` would mean, without running them.
- Complete the daily DSA Reverse Linked List practice.

## Mentor checkpoint

Ask the learner to read the service's `Active:` line and explain active/running versus failed. Ask what the journal lines or the permission-denied message show. Verify no `sudo`, group change, service action or configuration change was attempted. If logs are restricted, check that the learner records the boundary accurately rather than bypassing it.
