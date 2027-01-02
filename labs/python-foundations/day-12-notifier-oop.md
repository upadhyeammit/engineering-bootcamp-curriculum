# Day 12 Lab — Notification OOP

## Purpose

Practise inheritance, method overriding and composition by building a notifier family and an alert service that uses a notifier without knowing its concrete type.

## Workbook alignment

- **Day:** 12
- **One mandatory core task:** Implement the OOP notification example: a base `Notifier`, `EmailNotifier` and `ConsoleNotifier`, and an `AlertService` that receives a `Notifier`.
- **Read first:** [Lesson 12 — Inheritance, Composition and OOP](../../subjects/python/lessons/12-inheritance-composition-and-oop.md)
- **Assessment:** [Gate 12 — Functions, Modules and OOP](../../assessments/gate-12-functions-modules-oop.md) uses this task and earlier Days 7–12 core evidence.
- **Optional today:** A `FakeNotifier` test, extra notifier variants and the Fedora process lab. They are not required for daily completion.

## Starting state

You have completed Day 11's supporting class lesson and can:

- define a class with `__init__`;
- create objects;
- store attributes on `self`;
- define and call methods;
- raise `ValueError` or another exception when needed.

Create a project folder:

```bash
mkdir -p ~/engineering/day12
cd ~/engineering/day12
pwd
```

## Required files

```text
day12/
└── notifications.py
```

## Exact instructions

### 1. Define the base class

In `notifications.py`, create a base class named `Notifier`.

It must define:

```python
class Notifier:
    def send(self, message):
        ...
```

`send` should raise `NotImplementedError` with a clear message. This is a signal that subclasses must provide their own `send` method.

### 2. Create the two concrete notifiers

Create two subclasses:

- `EmailNotifier(Notifier)` — overrides `send(self, message)` and prints a simulated email line beginning with `Email:`.
- `ConsoleNotifier(Notifier)` — overrides `send(self, message)` and prints a console line beginning with `Console:`.

Both must accept `message` and use it in their output. Do not import email libraries or connect to a server. This is a simulation only.

### 3. Create `AlertService` with composition

Create `AlertService`:

- `__init__(self, notifier)` receives a notifier object and stores it on `self`.
- `alert(self, message)` calls `self.notifier.send(message)`.

`AlertService` must **not** inherit from `Notifier`. It has a notifier; it is not a notifier.

`AlertService` must **not** create its own `EmailNotifier` or `ConsoleNotifier` inside `__init__`. The notifier is supplied by the caller.

### 4. Add a demonstration

Add an `if __name__ == "__main__":` block that:

1. creates an `AlertService` with `EmailNotifier()`;
2. calls `alert("Server room temperature is high")`;
3. creates an `AlertService` with `ConsoleNotifier()`;
4. calls `alert("Server room temperature is high")` again.

Expected demo output:

```text
Email: Server room temperature is high
Console: Server room temperature is high
```

Your message can be different, but the same message must be shown once through each notifier.

### 5. Run and verify

From `~/engineering/day12`:

```bash
python3 notifications.py
```

Check that both lines appear, no real email is sent, no network connection is attempted and no traceback is shown.

### 6. Optional `FakeNotifier`

Only if time permits, add a class:

```python
class FakeNotifier(Notifier):
    ...
```

It can store messages in a list or count calls. Check the list length or count after calling `AlertService.alert(...)`. This is useful practice but explicitly optional.

## Expected behaviour

The program defines:

- a base `Notifier` class with a `send` method that raises `NotImplementedError`;
- an `EmailNotifier` that inherits from `Notifier` and overrides `send`;
- a `ConsoleNotifier` that inherits from `Notifier` and overrides `send`;
- an `AlertService` that receives a notifier and calls its `send` method.

The demonstration prints a simulated email line and a console line for the same alert message. No real email is sent.

## Acceptance criteria

- [ ] `Notifier` is the base class.
- [ ] `EmailNotifier` and `ConsoleNotifier` both inherit from `Notifier`.
- [ ] Both subclasses override `send(self, message)`.
- [ ] `AlertService.__init__` receives a notifier.
- [ ] `AlertService.alert` calls `self.notifier.send(message)`.
- [ ] The same `AlertService` logic is demonstrated with both notifier types.
- [ ] No real email or network connection is used.
- [ ] The learner can explain inheritance, overriding and composition in their own words.

## Suggested test cases

| Check | Expected observation |
|---|---|
| Run `python3 notifications.py` | Prints both the simulated email line and the console line |
| Inspect `EmailNotifier` class declaration | Inherits from `Notifier` and overrides `send` |
| Inspect `ConsoleNotifier` class declaration | Inherits from `Notifier` and overrides `send` |
| Inspect `AlertService.__init__` | Stores the supplied notifier on `self` |
| Inspect `AlertService.alert` | Calls `send(message)` on the stored notifier |
| Create `AlertService(ConsoleNotifier())` | Works without changing `AlertService` |
| Create `AlertService(EmailNotifier())` | Works without changing `AlertService` |
| Instantiate `Notifier()` and call `send("x")` | Raises `NotImplementedError` |
| Optional: `FakeNotifier` | Records messages or increments a count |

## Common failure modes

| Symptom | Likely cause | Fix |
|---|---|---|
| `NotImplementedError` when the demo runs | A subclass forgot to override `send`, so the base method executed. | Add `send(self, message)` to both subclasses. |
| `TypeError: send() missing ... argument` | `send` was defined without `message` or called incorrectly. | Check both definition and call. |
| `AttributeError: ... has no attribute 'send'` | `AlertService` received a non-notifier or wrong object. | Pass `EmailNotifier()` or `ConsoleNotifier()` to `AlertService`. |
| `NameError: name 'Notifier' is not defined` | Class order is wrong or spelling differs. | Define `Notifier` before the subclasses. |
| `TypeError` creating `AlertService` | Forgot to pass a notifier. | Use `AlertService(ConsoleNotifier())`. |
| Class declaration is `class EmailNotifier:` | Missing inheritance. | Use `class EmailNotifier(Notifier):`. |
| `AlertService` creates its own `EmailNotifier` | Composition dependency is not being injected. | Receive the notifier in `__init__` and store it. |
| Real email/network code appears | Scope boundary crossed. | Remove it; print only. |

## Evidence to submit

Save in your individual journey repository:

- `notifications.py`;
- terminal output showing the demo with both notifiers;
- a short written explanation of:
  - why `EmailNotifier` and `ConsoleNotifier` inherit from `Notifier`;
  - what method overriding means in this example;
  - why `AlertService` uses composition instead of inheritance;
  - why no real email is sent.

## Definition of done

The program runs with both notifier implementations, the classes use inheritance and overriding correctly, `AlertService` receives a notifier through composition, and the learner can explain the design and safety boundary.

## Optional practice

After the core task works and you can explain it:

- Add `FakeNotifier` and verify the number of messages recorded.
- Add a third simulated notifier that writes to a local disposable file. Keep it optional.
- Ask yourself: if a new notifier class is added, does `AlertService` need to change? Explain why not.

## Mentor notes

See [Mentor notes — Days 7–12](../mentor-notes/days-07-12.md#day-12) for hints and expected observations.

- Ask the learner to point to the `class` line that shows inheritance.
- Ask them to point to the method that is overridden.
- Ask them to show where the `Notifier` object enters `AlertService`.
- Do not make `FakeNotifier` required; it is optional reinforcement.
- Use this artifact and earlier core evidence for [Gate 12](../../assessments/gate-12-functions-modules-oop.md), not optional extensions.
