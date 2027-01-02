# Linux and Fedora

## Learning goal

Become comfortable using a Fedora workstation, understanding the filesystem, inspecting system state, and performing routine development tasks safely.

## Suggested progression

1. Desktop, terminal, shell, and command concepts.
2. Current directory and filesystem navigation.
3. Listing, creating, copying, and moving files.
4. Absolute and relative paths.
5. Reading text files and command output.
6. Users, groups, and permissions.
7. Processes and resource inspection.
8. Package management with DNF.
9. Environment variables and PATH.
10. Logs and basic troubleshooting.
11. Services and system information at an introductory level.

## Beginner commands

Examples to learn and explain:

```bash
pwd
ls
cd
mkdir
touch
cp
mv
cat
less
head
tail
grep
find
whoami
id
ps
free
df
```

Do not treat this as a command-memorisation list. Learn what each command reads or changes.

## Day lessons

- [Lesson 01 — Filesystem Navigation](lessons/01-filesystem-navigation.md) — Day 19
- [Lesson 02 — File Search and Pipelines](lessons/02-search-and-pipelines.md) — Day 20
- [Lesson 03 — Permissions and Ownership](lessons/03-permissions-and-ownership.md) — Day 21
- [Lesson 04 — Processes, PIDs and Safe SIGTERM](lessons/04-processes-and-signals.md) — Day 22
- [Lesson 05 — Services, Logs and journald Permissions](lessons/05-services-and-logs.md) — Day 24

The matching task labs are in the [Linux and Fedora labs index](../../labs/linux-fedora/README.md).

## Safety boundaries

Use read-only inspection first. Do not experiment with partitioning, bootloader changes, destructive filesystem commands, firewall changes, or privileged service modifications without mentor supervision.

## Evidence

Record commands, their purpose, sample output with sensitive details removed, and a short explanation of what the learner observed.
