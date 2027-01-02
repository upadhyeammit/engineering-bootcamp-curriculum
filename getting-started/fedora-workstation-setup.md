# Fedora Workstation Setup

## Purpose

This guide prepares a Fedora workstation for beginner software-development practice. Follow it with a mentor during the first setup. Do not change disk partitions or boot configuration as part of this guide.

## First checks

Open the terminal application and run:

```bash
cat /etc/fedora-release
whoami
pwd
uname -m
```

Understand what each command reports before continuing.

## Update Fedora

Use the graphical Software application where possible. If using the terminal, review the command with the mentor before running:

```bash
sudo dnf upgrade --refresh
```

A system update can take time and may require a restart.

## Install basic tools

With mentor guidance:

```bash
sudo dnf install git python3 python3-pip python3-virtualenv code
```

Package names and availability can vary by Fedora release and enabled repositories. If a package is unavailable, stop and investigate rather than adding an unfamiliar repository.

## Verify tools

```bash
python3 --version
git --version
```

If VS Code was installed through another supported method, open it from the application launcher and check its version in the Help menu.

## Create a practice directory

```bash
mkdir -p ~/engineering-practice
cd ~/engineering-practice
pwd
```

Use this directory for temporary, general practice only. It is not the location for mandatory daily deliverables. Those belong in the matching `~/engineering/dayNN` folder (for example, `~/engineering/day01` for Day 1). Keep the required deliverables and evidence in the learner's individual GitHub journey repository. You do not need to move the whole `engineering-practice` folder into that repository.

## Terminal safety

- Read a command before pressing Enter.
- Be especially careful with `sudo`, `rm`, redirection (`>`), and commands that modify disks or partitions.
- Do not paste commands that download and immediately execute remote scripts.
- If output differs from the guide, stop and ask the mentor.

## Completion check

The learner should be able to open a terminal, identify their current directory, check the Fedora version, check Python and Git versions, and create a practice directory.
