# Student Dry-Run Observation — Days 1–6

Use one copy per learner. Observe the learner following the published instructions with their own Fedora workstation and individual journey repository. Do not teach through the task during the first attempt; record where a prompt is needed, then provide guidance after noting the point of friction.

## Session details
- Learner:
- Date:
- Fedora version / desktop:
- Python version:
- Mentor:
- Repository / branch:

## Observation scale
- **I** — completed independently from the written instructions.
- **P** — completed after a prompt or clarification.
- **M** — mentor had to demonstrate or intervene.
- **N/O** — not observed.

Record the exact instruction or phrase that caused difficulty. Avoid marking a task successful only because the mentor explained it.

## Day-by-day observations

| Day | Task | Setup and navigation | Understands instructions | Independent implementation | Tests/output | Explains solution | Notes / exact friction |
|---:|---|---|---|---|---|---|---|
| 1 | Four-operation calculator | | | | | | |
| 2 | Grade calculator | | | | | | |
| 3 | Multiplication table | | | | | | |
| 4 | Case-insensitive vowel counter | | | | | | |
| 5 | Dictionary phonebook | | | | | | |
| 6 | CSV average report | | | | | | |

## Environment and workflow
- [ ] python3 --version works without changing system packages.
- [ ] Learner can create and enter the named project folders.
- [ ] Learner can create and save .py files in the correct location.
- [ ] Learner can run a script from Konsole and identify its output.
- [ ] Learner can recover from a wrong working directory using pwd and ls.
- [ ] No unnecessary sudo, package installation, or system configuration changes were made.

## Day-specific checks

### Day 1 — Calculator
- [ ] Learner understands that input() returns text.
- [ ] Learner converts both inputs to float.
- [ ] Learner tests all three workbook pairs.
- [ ] Learner does not add conditionals or division-by-zero handling prematurely.

### Day 2 — Grade calculator
- [ ] Learner implements the exact grade bands.
- [ ] Learner tests all valid boundaries.
- [ ] Learner rejects marks below 0 and above 100.
- [ ] Learner can explain why condition order matters.

### Day 3 — Multiplication table
- [ ] Learner uses a loop and a suitable range.
- [ ] Exactly ten results are printed.
- [ ] Learner can explain why the stop value is 11.

### Day 4 — Vowel counter
- [ ] Learner normalises case before counting.
- [ ] Counter is initialised before the loop.
- [ ] Empty and mixed-case inputs work.
- [ ] Learner explains why punctuation and spaces are ignored.

### Day 5 — Phonebook
- [ ] Learner chooses a dictionary for key-based lookup.
- [ ] Add, find, update and missing-name behaviour work.
- [ ] Duplicate-name behaviour is deliberate and explained.
- [ ] No functions or classes are required or introduced as a dependency.

### Day 6 — CSV report
- [ ] Learner copies the supplied fixture into the project directory.
- [ ] Learner uses csv.DictReader.
- [ ] All five rows are read.
- [ ] Total is 380 and average is 76.0.
- [ ] Missing-file/malformed-data handling is not treated as a Day 6 requirement.

## Debrief
1. Which instruction did the learner reread most often?
2. Which term or concept needed an explanation not present in the material?
3. Where did the learner make a wrong assumption?
4. Which error message was difficult to interpret?
5. Could the learner explain the final program without reading it line by line?
6. Did the six-hour schedule leave enough time for the core task and evidence?

## Exit decision
- [ ] **Ready:** learner completed the core tasks independently and explained the work.
- [ ] **Ready with revisions:** core tasks completed, but specific material changes are needed.
- [ ] **Not ready:** prerequisite, instruction, environment, or scope problems need resolution before scaling.

### Required follow-up
List exact changes to make in the lesson, lab, workbook, or setup guide. Keep learner-specific performance notes in the learner's private journey repository, not in this shared curriculum repository.
