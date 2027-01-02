# Day 28 Lab — Read-Only Network Inspection

## Purpose

Inspect local interfaces and addresses, routing and neighbours using read-only Fedora networking tools, and record evidence for Gate G4. This is the one mandatory core task for Day 28.

## Workbook alignment

- **Day:** 28
- **One mandatory core task:** Use `ip addr`, `ip route` and `ip neigh` to inspect the local interface addresses, routing information and neighbour information, and record the required evidence.
- **Read first:** [Networking Lesson 01 — Interfaces, Routes and Neighbours](../../subjects/networking/lessons/01-interfaces-routes-and-neighbours.md)
- **Gate G4 connection:** Day 28 networking evidence is required for Gate G4. The workbook Gate G4 evidence summary omits it; this plan records the discrepancy and requires the evidence.
- **Optional today:** `ping` by IP versus hostname, packet-loss comparison, `tracepath` when available, `ip -br` formatting, daily DSA graph represented with a dictionary. They are not additional required deliverables.
- **Weekly consolidation:** Day 28 is a weekly consolidation day. The weekly review routine is part of the day and is not a second deliverable.

## Starting state

You have completed Days 19–27 and are comfortable with read-only terminal inspection.

## Safety boundary

- Use **read-only** commands only.
- Do **not** use `sudo`.
- Do **not** change network configuration, edit connection settings, stop/start services, or modify interfaces or routes.
- If an optional `ping` or `tracepath` command is unavailable or restricted, record the exact result/error and move on. Do not change network settings to force success.
- Keep evidence in your private journey workspace. Share only what the gate needs and avoid unnecessary sensitive network details.

## Exact instructions

### 1. Inspect interfaces and addresses

```bash
ip addr
```

From the output, identify:

- an interface name (for example `enp1s0`, `wlan0`; `lo` is the loopback interface);
- a private IPv4 address on that interface (a real network interface, not loopback).

### 2. Inspect routes

```bash
ip route
```

From the output, identify the default route line, for example:

```text
default via 192.168.1.1 dev enp1s0 ...
```

The address after `via` is the default gateway.

### 3. Inspect neighbours

```bash
ip neigh
```

Record the entries shown, or, if the command prints nothing, explicitly record that `ip neigh` returned no entries and show the command you ran. An empty neighbour cache is a valid observation and not a failure.

### If an address or default route is absent

If `ip addr` shows no private IPv4 address on a real network interface, or `ip route` shows no `default via` route, record that exact observation. This can happen when the workstation is disconnected or the network does not provide IPv4 routing. Do not invent values or change network settings. Ask the mentor to confirm the intended network connection. If the field remains unavailable, include the output and the mentor-confirmed environment limitation in the evidence; do not treat the missing field alone as a learner mistake.

### 4. Save evidence

Save the commands and outputs/notes in `~/engineering/day28/evidence.txt` or your private journey workspace, including:

- the interface name and its private IP address;
- the default gateway from `ip route`;
- the neighbour entries or the recorded empty result;
- a plain-language explanation of what each of the three commands shows and what fields mean.

## Evidence to submit

- Captured read-only output or notes for all three commands: `ip addr`, `ip route` and `ip neigh`.
- Identification of an interface, private IP address and default gateway when present, plus neighbour information or an explicit empty result; if private IPv4/default route is unavailable, the exact output and mentor-confirmed environment limitation.
- A plain-language explanation of each command and why it is read-only.
- This evidence must be included in the Gate G4 evidence pack.

## Acceptance criteria

- [ ] Demonstrate all three mandatory commands: `ip addr`, `ip route` and `ip neigh`.
- [ ] Correctly identify an interface, private IP address and default gateway when they are present; if a private IPv4 address or default route is absent, record the exact output and mentor-confirmed environment limitation without changing configuration.
- [ ] Report neighbour information or explicitly and accurately record an empty neighbour result.
- [ ] Explain in plain language what each command shows and that all commands are read-only and make no network changes.
- [ ] The evidence is included with Gate G4 materials.
- [ ] No `sudo`, network configuration change, connection edit, service change or interface/route modification occurs.

## Optional practice (not required)

- Compare `ping` by IP address with `ping` by hostname (for example `ping -c 3 1.1.1.1` and `ping -c 3 example.com`) only if permitted; optional.
- If `ping` is available, discuss or compare packet-loss behaviour; do not change network settings to make it succeed.
- Run `tracepath example.com` if available and permitted; record any error/restriction.
- Try `ip -br addr` for a compact view.
- Complete the daily DSA graph represented with a dictionary practice.

## Mentor checkpoint

Ask the learner to point to the interface name, private IP, default route/gateway and neighbours in their captured output. Ask what `ip route` and `ip neigh` tell us that `ip addr` alone does not. Verify read-only execution and confirm that Gate G4 evidence includes this Day 28 work. Confirm the weekly review routine is done as review, not an extra deliverable.
