# Networking Lesson 01 — Interfaces, Routes and Neighbours

## Workbook alignment

- **Day:** 28
- **Block:** B — Main lab
- **Prerequisites:** Days 19–27 terminal navigation and safe read-only inspection habits.
- **Mandatory core task:** Use read-only Fedora networking tools to inspect interfaces and addresses with `ip addr`, routing with `ip route`, and neighbours with `ip neigh`; record the required evidence for Gate G4.
- **Optional today:** `ping` by IP versus hostname, packet-loss comparison, `tracepath` when available, `ip -br` formatting, daily DSA graph represented with a dictionary. These are reinforcement only.

## Learning objectives

By the end of this lesson, I can:

- explain what a network interface and an IP address are;
- read interface names and private IPv4 addresses from `ip addr`;
- read the routing table and identify the default route/gateway with `ip route`;
- read neighbour entries with `ip neigh`;
- explain the difference between what `ip addr`, `ip route` and `ip neigh` show;
- explain why these inspection commands are read-only and safe for beginners.

## New words

| Word | Plain-language meaning |
|---|---|
| Network interface | A connection point for network traffic, such as a wired or wireless adapter. Names may look like `lo`, `enp1s0` or `wlan0`. |
| IP address | A number that identifies an interface on a network, such as `192.168.1.25`. |
| Private IP address | An address from a private range, such as `10.x.x.x`, `172.16.x.x`–`172.31.x.x` or `192.168.x.x`, used inside local networks. |
| Loopback | The local-only interface `lo` with address `127.0.0.1`; it never leaves the machine. |
| Route | A rule telling the system where to send traffic for a destination. |
| Default route/gateway | The router used when no more specific route matches. In `ip route` it appears as `default via <address> dev <interface>`. |
| Neighbour | A device on the same local network whose link-layer address the system has learned or is trying to learn. |
| `ip` | The modern tool for inspecting (and changing) network configuration. In this lesson we use only read-only forms. |
| `ping` | Sends small test messages to check reachability; optional reinforcement here. |
| `tracepath` | Shows the path/hops traffic takes to a destination; optional when available. |

## Mental model: address, route, neighbour

Three different questions need three different commands:

1. **`ip addr`** — “What interfaces exist on this machine, and what addresses do they have?”
2. **`ip route`** — “Where does traffic go? Which router is the default gateway?”
3. **`ip neigh`** — “Which nearby devices on this local network does this machine know about?”

The commands only **read** current state. They do not change addresses, routes, interfaces or connections. Changing those settings is outside this lesson and is prohibited without mentor supervision.

## What the output looks like

> The exact output is different on every machine. Below is a labelled example, not an expected value to memorise.

### `ip addr`

```text
1: lo: <LOOPBACK,UP,LOWER_UP> ...
    inet 127.0.0.1/8 scope host lo
2: enp1s0: <BROADCAST,MULTICAST,UP,LOWER_UP> ...
    inet 192.168.1.25/24 brd 192.168.1.255 scope global dynamic enp1s0
```

Read it as:

- `1: lo` and `2: enp1s0` are interface names;
- `inet 127.0.0.1/8` is the loopback IPv4 address;
- `inet 192.168.1.25/24` is this machine's private IPv4 address on `enp1s0`;
- `/24` is the prefix length (the network size), not part of the address itself.

There may also be `inet6` lines for IPv6 addresses. You only need to identify an interface and a private IPv4 address for the core task.

### `ip route`

```text
default via 192.168.1.1 dev enp1s0 proto dhcp src 192.168.1.25 metric 100
192.168.1.0/24 dev enp1s0 proto kernel scope link src 192.168.1.25
```

Read it as:

- `default via 192.168.1.1 dev enp1s0` means traffic with no more specific route goes through router `192.168.1.1` on interface `enp1s0`;
- `192.168.1.0/24 dev enp1s0` is the direct local network route.

The **default gateway** is the address after `via` on the `default` line.

### `ip neigh`

```text
192.168.1.1 dev enp1s0 lladdr aa:bb:cc:dd:ee:ff REACHABLE
```

Read it as:

- `192.168.1.1` is a neighbour IP address on `enp1s0`;
- `lladdr ...` is its link-layer address;
- `REACHABLE` is the current neighbour-cache state.

On a quiet or freshly started machine, `ip neigh` may print **nothing**. That is a valid observation: record that it returned no entries and show the command you ran. Do not try to force entries or change networking settings.

## If the workstation has no private IPv4 address or default route

A disconnected workstation, an IPv6-only network or a local network configuration may show no private IPv4 address or no `default via` route. This is an environmental observation, not a reason to change the machine.

- Record the exact `ip addr` and `ip route` output and state which expected field is absent.
- Do not invent an address or gateway, and do not change network settings, restart networking or use `sudo` to force a result.
- Ask the mentor to confirm that the workstation is connected to its intended network. If the field is still genuinely unavailable, record the limitation and have the mentor assess the explanation as an environment exception rather than marking the learner's command interpretation incorrect.

## Guided practice

This practice prepares you for the lab; it is not a second required deliverable.

Before running each command, predict in one sentence what question it answers:

1. What command shows interface names and addresses?
2. What command shows the default gateway?
3. What command shows nearby neighbour entries?
4. If `ip neigh` prints nothing, is that an error?
5. Why must you not run commands that change network configuration?

Then complete the [Day 28 lab](../../../labs/networking/day-28-network-inspection.md) and record the actual output on your machine.

## Common mistakes

| Mistake | Problem | Correction |
|---|---|---|
| Memorising example addresses as expected output | Every machine and network differs. | Read your own output and identify the fields. |
| Confusing an interface name with an IP address | They answer different questions. | Interface names are labels such as `enp1s0`; IP addresses look like `192.168.1.25`. |
| Treating `127.0.0.1` as a private network address to report | Loopback is local-only. | Identify a real interface/private IP; loopback may be mentioned but is not the machine's LAN address. |
| Thinking empty `ip neigh` output means failure | The cache can be empty. | Record “no entries” and show the command. |
| Using `sudo` or changing settings to get “better” output | Changes network state and is prohibited. | Use read-only commands; record what you see or any error. |
| Including unnecessary sensitive details in shared notes | Network details are machine-specific. | Keep evidence in your private journey workspace and share only what the gate needs. |
| Assuming `ping`/`tracepath` must succeed | Networks may block these tools. | They are optional; record any restriction and move on. |

## Check your understanding

1. What does `ip addr` show?
2. What does `ip route` show, and how do you spot the default gateway?
3. What does `ip neigh` show, and what if it prints nothing?
4. Which of these commands is read-only?
5. Why does `ip route` tell you something that `ip addr` alone does not?

## Mandatory core task

Complete the [Day 28 lab](../../../labs/networking/day-28-network-inspection.md) using only read-only commands.

**Deliverable:** Save `ip addr`, `ip route` and `ip neigh` output or notes. Identify an interface, private IPv4 address and default gateway when present, and record neighbour entries or an empty result. If the private IPv4 address or default route is absent, include the exact output and the mentor-confirmed environmental limitation instead of inventing a value or changing configuration. Add a plain-language explanation of each command and include this evidence in your Gate G4 pack.

## Reflection

- What can I now do?
- Which field in the output is still unclear?
- What evidence shows that I inspected the network without changing it?
