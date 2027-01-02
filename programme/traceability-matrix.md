# Curriculum Traceability Matrix

**Baseline:** Checkpoint 1 — 2 January 2027  
**Purpose:** connect every workbook day’s single mandatory core task to the curriculum guide and the teaching/lab asset that must support it.

## Rules

- The workbook remains authoritative for the daily order, exact task, prerequisites, validation inputs, acceptance criteria and learner evidence.
- This matrix maps the canonical daily core-task list to curriculum assets. A target path marked planned is not an existing file.
- Each day has exactly one mandatory core task. Other subject exercises and DSA practice remain optional/reinforcement unless selected as the core task.
- On DSA milestone days, use the workbook's DSA block prompt as the preparation for that day's DSA core task. The separate `Learn first` field describes the primary subject block and should not be treated as the DSA prerequisite on those days.
- Build and test the teaching asset before changing its status from planned/gap to complete.

## Day-by-day mapping

| Day | Mandatory core task | Subject guide | Supporting asset target | Status after initial pilot work |
|---:|---|---|---|---|
| 1 | Build a two-number, four-operation calculator using input, float conversion, variables and arithmetic. No conditional logic yet. | `subjects/python/README.md` | Existing lessons 01 + 02; mandatory calculator exercise is in Lesson 01 | Specification dry-run passed; student workstation dry-run pending |
| 2 | Build a grade calculator for one mark using the documented grade bands. | `subjects/python/README.md` | Existing Lesson 03 includes the grade-calculator task | Specification dry-run passed; student workstation dry-run pending |
| 3 | Build a multiplication-table program for a number from 1 through 10. | `subjects/python/README.md` | Existing Lesson 04 includes the multiplication-table task | Specification dry-run passed; student workstation dry-run pending |
| 4 | Implement DSA Bank Day 4: a case-insensitive vowel counter. | `subjects/dsa/README.md` | DSA string traversal lesson + Day 4 lab committed; test examples checked | Draft committed; specification checks passed (empty, mixed-case, uppercase, no-vowel); student workstation dry-run pending |
| 5 | Build a dictionary-based phonebook with add, find and update operations. | `subjects/python/README.md` | Python collections lesson + Day 5 phonebook lab committed | Draft committed; add/find/update/missing-name specification checks passed; student workstation dry-run pending |
| 6 | Read the supplied students.csv and print the average marks. | `subjects/python/README.md` | Python files/CSV lesson + Day 6 lab + students.csv committed | Fixture verified: 5 rows, total 380, average 76.0; student workstation dry-run pending. Workbook scope clarified: missing-file/malformed-data handling and cross-directory execution are deferred; JSON round-trip is optional. |
| 7 | Create math utility functions and import/call them from a separate program. | `subjects/python/README.md` | Python Lesson 07 + Day 7 lab + mentor notes committed | Draft committed; reference behaviour and deterministic checks passed; student workstation dry-run pending |
| 8 | Implement DSA Bank Day 8: valid palindrome using normalisation and two pointers. | `subjects/dsa/README.md` | DSA Lesson 02 + Day 8 lab + supporting Python Lesson 08 committed | Draft committed; normalisation and two-pointer reference checks passed; student workstation dry-run pending. Supporting Python argument/scope lesson is optional learning, not a second deliverable. |
| 9 | Create and use a small texttools package. | `subjects/python/README.md` | Python Lesson 09 + Day 9 lab + mentor notes committed | Draft committed; package import and function contract checks passed; student workstation dry-run pending |
| 10 | Build a command-line division program handling invalid input and division by zero separately. | `subjects/python/README.md` | Python Lesson 10 + Day 10 lab + mentor notes committed | Draft committed; valid, nonnumeric and zero-divisor CLI checks passed; student workstation dry-run pending. Custom exception class deferred until after Day 11 classes. |
| 11 | Implement DSA Bank Day 11: Two Sum, explaining brute force before the dictionary approach. | `subjects/dsa/README.md` | DSA Lesson 03 + Day 11 lab + supporting Python Lesson 11 committed | Draft committed; brute-force and dictionary reference checks passed; student workstation dry-run pending. Supporting Python class lesson is optional learning, not a second deliverable. |
| 12 | Implement the OOP notification example: a base Notifier, EmailNotifier and ConsoleNotifier, and an AlertService that receives a Notifier. | `subjects/python/README.md` | Python Lesson 12 + Day 12 lab + Gate G2 assessment + mentor notes committed | Draft committed; notification demo check passed; Gate G2 ready for mentor use; student workstation dry-run and learner gate validation pending |
| 13 | Write generators for non-empty log lines and lines containing ERROR. | `subjects/python/README.md` | Python Lesson 13 + Day 13 lab + sample.log integrated | Draft committed; fixture checks passed (7 non-empty lines, 2 uppercase ERROR lines, exhaustion and missing-file timing); learner workstation dry-run pending. Workbook deliverable is `log_lines.py`. |
| 14 | Produce the top three student records with the specified sort and tie-break rules. | `subjects/python/README.md` | Python Lesson 14 + Day 14 lab + student_records.json integrated | Draft committed; sorting checks passed for ties, score 0, empty input and source-order preservation; learner workstation dry-run pending. Top-three sorting is core; passed/department/mapping outputs are optional. |
| 15 | Debug the supplied script with pdb and add useful logging to a second script. | `subjects/python/README.md` | Python Lesson 15 + Day 15 lab + debugging/logging fixtures integrated | Draft committed; buggy fixture reproduces the three defects; reference fixes and logging outputs checked in a temporary copy; learner workstation dry-run pending |
| 16 | Implement DSA Bank Day 16: Valid Parentheses using a stack. | `subjects/dsa/README.md` | DSA Lesson 04 + Day 16 lab integrated; optional Python venv preview | Draft committed; reference checks passed for `""`, `"()"`, `"()[]{}"`, `"([])"`, `"([)]"`, `"(]"`, `"((("`, `")"`; learner workstation dry-run pending. venv/pytest preview is optional and belongs with Day 17. |
| 17 | Create a project virtual environment, install pytest, build calculator.py and a test suite with at least ten cases, and record pytest in requirements.txt. | `subjects/python/README.md` | Python Lesson 17 + Day 17 lab integrated; Gate G3 assessment added | Draft committed; project workflow validated in a temporary environment (17 collected cases passed; deliberate failure observed and restored); learner workstation dry-run and observed gate conversation pending |
| 18 | Implement DSA Bank Day 18: Maximum Average Subarray I using a sliding window. | `subjects/dsa/README.md` | DSA Lesson 05 + Day 18 lab + Gate G3 assessment integrated; optional Ruff/PEP 8 preview | Draft committed; reference checks passed (12.75, k=1 → 5.0, k=n → 2.0, all-negative → -3.5); Gate G3 ready for mentor use; learner workstation dry-run and observed gate conversation pending. Ruff/compileall are optional and not gate conditions. |
| 19 | Navigate the filesystem using pwd, ls, cd and Home-relative paths. | `subjects/linux-fedora/README.md` | Linux Lesson 01 + Day 19 lab + mentor notes committed | Draft committed; learner workstation dry-run and observed navigation evidence pending. Workbook folder typo is documented in the lab; use `~/engineering/day19`; `tree` optional with `find` fallback. |
| 20 | Build a find/grep pipeline to locate matching text in supplied practice files. | `subjects/linux-fedora/README.md` | Linux Lesson 02 + Day 20 lab + `day20/` fixture + mentor notes committed | Draft committed; deterministic fixture counts and expected matches checked locally; learner workstation dry-run pending. Counts, redirection and report file are optional. |
| 21 | Demonstrate file permissions using a disposable practice directory. | `subjects/linux-fedora/README.md` | Linux Lesson 03 + Day 21 lab + mentor notes committed | Draft committed; permission and execute-bit requirements are documented; learner workstation permission dry-run pending. Ownership is inspected read-only; no `chown`/`sudo`. |
| 22 | Inspect a process and safely stop a disposable process started by the learner. | `subjects/linux-fedora/README.md` | Linux Lesson 04 + Day 22 lab + mentor notes committed | Draft committed; exact-PID safety wording reviewed; learner-created process evidence and workstation dry-run pending. Broad name-based termination prohibited. |
| 23 | Implement DSA Bank Day 23: build and print a linked list, including empty and one-node cases. | `subjects/dsa/README.md` | DSA Lesson 06 + Day 23 lab + mentor notes committed | Draft committed; deterministic reference behaviour checks passed; learner workstation dry-run pending. Fedora/DNF is optional and not part of the milestone. |
| 24 | Inspect a running service and its logs without changing configuration. | `subjects/linux-fedora/README.md` | Linux Lesson 05 + Day 24 lab + mentor notes committed | Draft committed; read-only and journal permission-boundary wording reviewed; live Fedora `systemctl`/`journalctl` validation pending. No `sudo` or service/config changes. |
| 25 | Create system_summary.sh to report basic host and disk information. | `subjects/shell-scripting/README.md` | Shell Lesson 01 + Day 25 lab + mentor notes committed | Draft committed; script requirements are documented; learner workstation dry-run and host-specific output check pending. ShellCheck and failure demos optional. |
| 26 | Build backup_check.sh with directory validation, file counting and large-file reporting. | `subjects/shell-scripting/README.md` | Shell Lesson 02 + Day 26 lab + mentor notes committed | Draft committed; deterministic disposable-fixture contract checks passed; learner workstation dry-run pending. No real user/system test targets. |
| 27 | Implement DSA Bank Day 27: maximum depth of a binary tree using recursive DFS. | `subjects/dsa/README.md` | DSA Lesson 07 + Day 27 lab + optional `day27/marks.txt` + mentor notes committed | Draft committed; deterministic reference DFS checks passed; learner workstation dry-run pending. `awk`/`sed` marks report optional. |
| 28 | Use Fedora networking tools to identify interfaces, addresses, route and neighbour information. | `subjects/networking/README.md` | Networking Lesson 01 + Day 28 lab + mentor notes committed; Gate G4 assessment added | Draft committed; read-only `ip addr`/`ip route`/`ip neigh` contract reviewed; live network and learner gate validation pending. Gate G4 requires Day 28 evidence; workbook omission documented for separate update. |
| 29 | Implement DSA Bank Day 29: BFS traversal using a queue and visited set. | `subjects/dsa/README.md` | DSA trees/graphs lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 30 | Investigate A, AAAA and MX records for example.com using getent and dig. | `subjects/networking/README.md` | Networking lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 31 | Start a local HTTP server and inspect its socket and client request. | `subjects/networking/README.md` | Networking lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 32 | Use curl to inspect an HTTPS response, headers, status and timing. | `subjects/networking/README.md` | Networking lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 33 | Create a repository, stage selected files and make two separate commits. | `subjects/git-github/README.md` | Git/GitHub lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 34 | Create and verify .gitignore rules, then restore a disposable file. | `subjects/git-github/README.md` | Git/GitHub lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 35 | Create a feature branch and merge it into main. | `subjects/git-github/README.md` | Git/GitHub lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 36 | Connect a local Git repository to GitHub using an SSH remote, push main, then fetch and pull a change made on GitHub. | `subjects/git-github/README.md` | Git/GitHub lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 37 | Complete a small pull-request review cycle with a partner. | `subjects/git-github/README.md` | Git/GitHub lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 38 | Practise rebase, stash/pop and revert in a disposable repository. | `subjects/git-github/README.md` | Git/GitHub lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 39 | Prepare a local training database and verify psql and the service. | `subjects/postgresql-sql/README.md` | PostgreSQL/SQL lesson, dataset and lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 40 | Create the supplied product table and write SELECT queries using filtering and sorting. | `subjects/postgresql-sql/README.md` | PostgreSQL/SQL lesson, dataset and lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 41 | Create a sales table and write aggregate and GROUP BY queries. | `subjects/postgresql-sql/README.md` | PostgreSQL/SQL lesson, dataset and lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 42 | Create department and employee tables and demonstrate INNER and LEFT JOIN. | `subjects/postgresql-sql/README.md` | PostgreSQL/SQL lesson, dataset and lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 43 | Use subqueries, EXISTS and NOT EXISTS for the supplied questions. | `subjects/postgresql-sql/README.md` | PostgreSQL/SQL lesson, dataset and lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 44 | Redesign the supplied denormalised order table into customer, product, orders and order_item tables with constraints; demonstrate a transaction. | `subjects/postgresql-sql/README.md` | PostgreSQL/SQL lesson, dataset and lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 45 | Use EXPLAIN, an index and window functions on the supplied events table. | `subjects/postgresql-sql/README.md` | PostgreSQL/SQL lesson, dataset and lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 46 | Back up the training database and restore into a disposable database. | `subjects/postgresql-sql/README.md` | PostgreSQL/SQL lesson, dataset and lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 47 | Insert and select contacts using Psycopg parameter binding. | `subjects/postgresql-sql/README.md + subjects/python/README.md` | Python–PostgreSQL integration lab — planned | Gap: subject overview exists; detailed asset not yet present |
| 48 | Build safe_search.py using parameterised SQL for name search and a fixed allow-list for sort fields. | `subjects/postgresql-sql/README.md + subjects/python/README.md` | Python–PostgreSQL integration lab — planned | Gap: subject overview exists; detailed asset not yet present |
| 49 | Build csv_stats as a command-line project that reports row count, mean and top N rows. | `subjects/python/README.md` | Python CLI project lesson/lab — planned | Gap: subject overview exists; detailed asset not yet present |
| 50 | Refactor the supplied CSV script, add tests and exchange a review. | `programme/teaching-method.md` | Refactoring and peer-review lab — planned | Gap: subject overview exists; detailed asset not yet present |
| 51 | Inspect one shortlisted repository and document how to test and contribute. | `subjects/open-source/README.md` | Open-source contribution lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 52 | Reproduce a small issue or documentation defect in the selected open-source repository, implement a scoped fix/test/doc change and submit a PR. | `subjects/open-source/README.md` | Open-source contribution lab pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 53 | Build inventory_import to validate a CSV and import valid rows into PostgreSQL. | `projects/README.md` | Inventory import project — planned | Gap: subject overview exists; detailed asset not yet present |
| 54 | Implement DSA Bank Day 54: find the first occurrence of a substring; explain the scan and compare with Python's find(). | `subjects/dsa/README.md` | DSA substring-search lab — planned | Gap: subject overview exists; detailed asset not yet present |
| 55 | Complete the Linux troubleshooting drill using read-only inspection. | `subjects/linux-fedora/README.md` | Linux troubleshooting assessment lab — planned | Gap: subject overview exists; detailed asset not yet present |
| 56 | Trace a browser request to https://example.com through DNS, routing, TCP, TLS and HTTP, then collect local evidence using dig, ip route, ss and curl. | `subjects/networking/README.md` | End-to-end network trace lab — planned | Gap: subject overview exists; detailed asset not yet present |
| 57 | Complete the SQL interview exercise set using the employee/department dataset. | `subjects/postgresql-sql/README.md` | SQL interview exercise pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 58 | Complete the Git/GitHub collaboration exercise including conflict, PR review, merge and revert. | `subjects/git-github/README.md` | Git collaboration assessment lab — planned | Gap: subject overview exists; detailed asset not yet present |
| 59 | Complete Mock Technical Interview 1 as one integrated assessment. | `programme/assessment-framework.md` | Mock interview/final readiness pack — planned | Gap: subject overview exists; detailed asset not yet present |
| 60 | Complete the final independent readiness assessment across SQL, Git, Fedora and portfolio explanation. | `programme/assessment-framework.md` | Mock interview/final readiness pack — planned | Gap: subject overview exists; detailed asset not yet present |

**How to read the status column:** deterministic fixture/reference checks are mentor-side local checks. They do not mean a learner has completed a workstation dry-run or that live Fedora/network behaviour has been verified. Those remain explicitly pending until observed with the learner.

## Asset completion standard

A supporting asset is complete only when it includes:

1. Plain-language learning objective and the concepts the learner should understand first.
2. Prerequisites and setup steps that match the workbook sequence.
3. A short explanation and worked example appropriate for a beginner.
4. Exact lab instructions, sample inputs/data/files and expected outputs.
5. The workbook’s acceptance checks, plus normal, boundary and failure cases where relevant.
6. A clear evidence item to save in the learner’s journey repository.
7. A mentor note covering likely misconceptions, hints and safety boundaries.
8. A verified run on the intended Fedora/Python/PostgreSQL environment, as applicable.

## Checkpoint 1 baseline findings (before the pilot work)

- All eight subject overview README files exist.
- Python has four detailed lesson files and two notebooks; the first three workbook days have relevant lesson coverage, but their task-specific labs still need verification.
- DSA has a subject guide and the workbook problem bank, but no standalone teaching/lab pack.
- Linux/Fedora, Bash, networking, Git/GitHub, PostgreSQL/SQL and open-source have overview guides; detailed lesson packs, datasets and lab assets remain to be built.
- Dedicated mentor guidance, detailed mock-interview materials and verified student journey repositories remain outstanding.

## Core-task scope review

The workbook's validation column sometimes includes checks for the day's optional examples or adjacent subject practice, not just the selected core task. Those checks must not silently become extra mandatory work. The workbook Traceability Matrix has a per-day **Core-task scope audit** column; the key review flags are:

- **Prerequisite wording corrected in the checkpoint workbook:** Day 1's calculator uses `input()` and `float()`. The mapped lesson pair covers these, but the workbook's original learn-first wording did not name them; the checkpoint copy now does.\n- **Prerequisite sequencing:** Day 6's missing-file and malformed-mark handling should remain optional or be deferred until exception handling is taught on Day 10. The CSV read/average is the mandatory task; JSON round-trip is also optional.\n- **Clearly separate/optional checks:** Day 3 (sum/prime/guessing examples), Day 4 (palindrome/email examples), Day 8 (discount/tax), Day 10 (age/name validation), Day 11 (banking operations), Day 16 (pytest environment checks), Day 18 (compileall/Ruff), Day 23 (DNF package metadata), Day 27 (awk/missing-file checks), Day 29 (subnet arithmetic), and Day 54 (extra Two Sum/Valid Anagram problems).
- **Related extensions that should remain optional unless deliberately included in core acceptance:** Days 12, 14, 20, 22, 25, 28, 32, 34, 35, 41, 43, 55, 56 and 58.
- **Clarify assessment scope:** Day 60 lists two unseen problems in validation although the core task names SQL, Git, Fedora and portfolio readiness. Decide explicitly whether those problems are part of the final assessment or optional reinforcement.
- **Core-aligned validation:** keep tests that directly verify the selected core deliverable, such as Day 2's out-of-range grade rejection, Day 6's CSV file handling, Day 13's generator behaviour, and Day 53's transaction rollback on invalid inventory data.

This review preserves the programme rule: exactly one mandatory core task per day. If a validation item is not required to demonstrate that task, label it optional/reinforcement or move it to the appropriate day/asset. Do not expand a core task without checking time and beginner load.

## Fixture and dependency inventory

The workbook's Traceability Matrix includes a day-by-day fixture column. The following are the high-priority assets that must be created before the related labs can be run:

| Days | Required fixture or dependency |
|---|---|
| 6 | `students.csv` with five rows and a verified average. |
| 13 | Sample log containing blank, normal and ERROR lines. |
| 14–15 | Student records with tie cases; a buggy Python script and a separate logging exercise. |
| 20–21, 26 | Nested practice files and disposable directories/files for safe search, permissions and backup checks. |
| 29 | Five-node graph with a cycle and disconnected vertex, plus expected BFS order. |
| 34–35, 58 | Disposable Git repositories; later, a shared collaboration scenario with a seeded conflict and PR review. |
| 40–45 | Product, sales, employee/department, denormalised order and synthetic events datasets with verified expected results. |
| 47–48 | Training PostgreSQL contacts/search schema and safe parameter-binding/security test inputs. |
| 49–50 | CSV input, messy starter script and eight tests. |
| 51–52 | Curated beginner-friendly open-source shortlist and a reproducible small contribution target. |
| 53 | Inventory CSV including negative quantity and duplicate SKU cases, plus a disposable database. |
| 55, 57 | Sample system log and fresh SQL interview dataset with 12 query prompts. |

These fixtures are not considered available merely because the workbook calls them “supplied”. At Checkpoint 1, the repository audit found no populated labs directory or corresponding fixture bundle. Each asset must be committed and its expected output independently checked before the task is marked ready.

## Initial pilot-pack progress

A first beginner-facing pilot for Days 1–6 is now in the repository:

- Python setup guide for Fedora: `getting-started/python-setup.md`.
- Day 5 collections/dictionaries lesson and Day 6 files/CSV/JSON lesson.
- Day 4 DSA string-traversal lesson.
- Day 4 Count Vowels, Day 5 Phonebook and Day 6 CSV Report lab briefs.
- Synthetic `students.csv` fixture and data README. Its five rows total 380 marks; the expected average is 76.0. The CSV calculation, vowel-count cases, basic phonebook dictionary operations and a simple Python file run were smoke-tested in a clean temporary directory. A Fedora workstation and beginner-led dry-run are still pending.
- Lab and data indexes were added.

This is a **draft pilot**, not yet a validated teaching pack. The next quality step is a beginner dry-run: follow the instructions literally from a clean project directory, check every link and expected output, and remove any step that assumes a concept not yet taught. The first three existing Python lessons remain in place; their full beginner dry-run is also pending.

## Mentor-side desk dry-run — 2 January 2027

A mentor-side desk dry-run of the Days 1–6 specifications was completed against the workbook, lessons, labs, fixture and the two existing Python notebooks. Representative executable checks passed:

- Day 1: all three workbook calculator input pairs.
- Day 2: all 12 grade boundary/range values, including rejection of -1 and 101.
- Day 3: multiplication tables for inputs 1 and 10, each producing ten results.
- Day 4: empty text, “Hello World”, “AEIOU” and “rhythm”.
- Day 5: dictionary add, find, update and missing-key behaviour.
- Day 6: five CSV rows, total 380, average 76.0.

Two documentation defects were corrected during this pass:
- Day 2's illustrative conditional example now uses the exact workbook grade bands and explicitly rejects out-of-range marks.
- Day 6's literal escaped newline characters between the CSV explanation and DictReader example were replaced with normal Markdown paragraph spacing.

The Day 4 traceability target was also corrected to the actual committed DSA string-traversal lesson and vowel-count lab. Days 5 and 6 now point to their actual lesson/lab files and Day 6 fixture.

**Important boundary:** this is a mentor-side specification and representative-code check. It does not establish that Shravani or Kadambari can follow the instructions independently on their own Fedora workstations. Their learner-led observation remains pending.

## Days 7–12 draft pack progress

A beginner-facing draft for Days 7–12 is now in the repository:

- Python lessons 07–12, DSA milestone lessons 02–03, and one lab per mandatory core task.
- Day 7 `math_utils.py`, Day 9 `texttools` package, Day 10 `safe_division.py`, Day 12 `notifications.py`, Day 8 valid palindrome and Day 11 Two Sum.
- Supporting Python lessons for Day 8 arguments/scope and Day 11 classes/objects are scheduled Block A learning, not extra mandatory deliverables.
- Mentor notes covering hint ladders and misconceptions, and Gate G2 assessment guidance for Day 12.
- Optional extensions (`ticket_price.py`, `bank_account.py`, `FakeNotifier`, `validate_age.py`) are explicitly excluded from daily completion and from Gate G2.
- No new shared data fixtures were added for these days; examples use inline deterministic inputs and synthetic command-line values.

Local deterministic checks passed for the reference task behaviour, example CLI outputs/exit statuses, edge cases and all repository Markdown links. These checks do not replace learner validation: each learner's Fedora workstation dry-run and an observed Gate G2 conversation remain pending.

## Days 19–28 draft pack progress

A beginner-facing draft for Days 19–28 and Gate G4 is now in the repository:

- Linux/Fedora lessons 01–05 and labs for Days 19–22 and 24, including safe filesystem practice, deterministic Day 20 search fixture, read-only ownership inspection, exact-PID `SIGTERM`, and journal permission-boundary recording without `sudo` or group changes.
- Shell Scripting lessons 01–02 and labs for Days 25–26, including `system_summary.sh` and the explicit `backup_check.sh` recursive count / large-file / `None` / space-path / exit-code contract with disposable-fixture tests.
- Networking lesson 01 and Day 28 lab requiring read-only `ip addr`, `ip route` and `ip neigh` evidence; ping and `tracepath` remain optional.
- DSA milestone lessons 06–07 and labs for Days 23 (linked list) and 27 (Maximum Depth of Binary Tree), keeping implementations simple with no type hints, dataclasses or advanced abstractions.
- Mentor notes for Days 19–28 and Gate G4 assessment guidance in `assessments/gate-28-linux-bash.md`; Gate G4 requires Day 28 networking evidence and excludes optional practice.
- New shared fixtures: `labs/data/day20/` (12 log lines, non-log text file, documented matches and repeated IPs) and optional `labs/data/day27/marks.txt`.

Local deterministic checks passed for the Day 20 fixture counts/matches, reference shell script contract cases, reference Day 23 and Day 27 behaviours, repository Markdown links/code fences and absence of type annotations in mandatory DSA examples. These are mentor-side checks only: live Fedora `systemctl`/`journalctl`, permission/process/network observations, learner workstation dry-runs and observed Gate G4 conversations remain pending.

Workbook discrepancy recorded: the Gate G4 evidence list omits Day 28 networking even though Day 28 has a mandatory core task. The plan and Gate G4 require the Day 28 `ip addr`/`ip route`/`ip neigh` evidence and recommend a separate workbook update; the workbook was not modified.

## Next execution order

1. Review the day-by-day mappings and resolve any scope/prerequisite gaps.
2. Dry-run the Days 1–6 pilot pack and the Days 7–12 draft pack from a clean learner workspace, including the CSV fixture and all relative links.
3. Fix any issues found in the dry-run before scaling the pattern to later days.
4. Continue subject packs and lab assets in workbook order, then build the assessment and mentor toolkit for later days.

The detailed row-level fields (exact workbook scope, acceptance text, evidence, DSA milestone preparation, fixture dependencies and the per-day core-task scope audit) are maintained in the workbook’s **Traceability Matrix** sheet.
