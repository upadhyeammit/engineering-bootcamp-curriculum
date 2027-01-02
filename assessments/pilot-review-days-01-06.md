# Pilot Review — Days 1–6

**Review status:** mentor-side specification and representative-code desk dry-run completed on 2 January 2027. This is not a learner usability test and does not certify the students' Fedora workstations.

## Scope reviewed

- Workbook mandatory core tasks for Days 1–6.
- Python lessons 01–06 and the Day 4 DSA string lesson.
- Day 4–6 lab instructions.
- Fedora Python setup guide.
- The shared `students.csv` fixture and the workbook's assessment gate G1.

## Verification results

| Day | Mandatory core task | Checks performed | Result |
|---:|---|---|---|
| 1 | Four-operation calculator | Three workbook input pairs; arithmetic outputs checked | Pass |
| 2 | Grade calculator | All ten valid boundary values plus -1 and 101 rejection | Pass |
| 3 | Multiplication table | Exactly ten results for input 1 and input 10 | Pass |
| 4 | Case-insensitive vowel counter | Empty string, Hello World, AEIOU and rhythm | Pass |
| 5 | Dictionary phonebook | Add, find, update and missing-name behaviour | Pass |
| 6 | CSV average report | Five fixture rows, total 380 and average 76.0 | Pass |

These checks were executed in a temporary test directory using small reference implementations and the supplied fixture. They validate the workbook's expected behaviour and sample data, not the students' own code. They do not replace running each learner's own implementation or observing their explanation.

## Findings and corrections

### Day 6 — validation scope conflict

The workbook validation text previously asked learners to test missing files and malformed marks and show friendly errors, while the lesson and lab correctly deferred exception handling until Day 10. It also asked for execution from another working directory even though the lab's intended setup places the fixture beside the script.

**Correction made in the workbook:**
- The mandatory CSV task runs from `~/engineering/day06/` with the supplied fixture copied into that folder.
- The mandatory result is five rows, total 380, average 76.0.
- Missing-file and malformed-data handling, and execution from an unrelated working directory, are optional follow-up topics after Day 10.
- JSON round-trip and `file_copy.py` are explicitly optional reinforcement, not extra Day 6 deliverables.

### Other checks

- Day 1 calculator correctly avoids conditionals and division-by-zero handling.
- Day 2 lesson and workbook agree on grade bands and reject marks outside 0–100.
- Day 3 multiplication-table task is distinguishable from optional loop exercises.
- Day 4 DSA lesson and lab agree on lowercase normalisation and character counting. The lab adds a useful no-vowel test beyond the workbook's three required examples.
- Day 5 lesson and lab agree on dictionary add/find/update and missing-key behaviour; duplicate-name policy is discussed rather than over-prescribed.
- Python setup does not ask learners to modify system Python, use sudo, or create a virtual environment prematurely.

## Corrections made during the desk dry-run

- Updated the Day 2 illustrative conditional example to use the exact grade bands in the workbook and reject marks outside 0–100.
- Replaced literal escaped newline characters in the Day 6 CSV lesson with normal Markdown paragraph spacing.
- Corrected the traceability matrix's Day 4 target to the actual DSA string-traversal lesson and vowel lab, and updated Day 5–6 targets to the committed lesson/lab paths.
- Updated the workbook traceability statuses to distinguish mentor-side desk validation from learner-led workstation validation.

## Remaining validation before declaring Days 1–6 learner-ready

1. Run the setup guide on each student's actual Fedora workstation.
2. Have each student follow the lesson and lab without mentor intervention for the first attempt.
3. Record where instructions, terminology or expected outputs cause confusion.
4. Inspect each student's own code and ask them to explain it.
5. Confirm evidence lands in the correct individual journey repository.

## Exit decision

**Content/specification review: pass with the Day 6 clarification applied.**

**Learner usability and workstation validation: pending.** Do not mark Days 1–6 fully validated until the student dry-run is observed.
