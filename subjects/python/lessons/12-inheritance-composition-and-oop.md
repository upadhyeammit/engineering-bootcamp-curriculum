# Lesson 12 — Inheritance, Composition and OOP

## Workbook alignment

- **Day:** 12
- **Block:** A — Learn and explain; B — Main lab
- **Prerequisites:** Functions and return values (Day 7); modules and imports (Day 9); raising exceptions (Days 7 and 10); classes, objects, `self` and methods (Day 11).
- **Mandatory core task:** Implement the OOP notification example: a base `Notifier`, `EmailNotifier` and `ConsoleNotifier`, and an `AlertService` that receives a `Notifier`.
- **Assessment linkage:** Gate G2 — Functions, modules and OOP. See [Gate 12 — Functions, Modules and OOP](../../../assessments/gate-12-functions-modules-oop.md).
- **Optional today:** The `FakeNotifier` test, other extra examples and the Fedora process lab are reinforcement only. They are not extra completion requirements.

## Learning objectives

By the end of this lesson, I can:

- explain why one class can build on another through inheritance;
- override a method in a subclass;
- explain composition as a “has-a” relationship;
- describe polymorphism in plain English: the same method call works with different object types;
- implement a small base class, two subclasses and a service class that receives one of them;
- explain why `AlertService` does not need to know whether the notifier is email or console.

## New words

| Word | Plain-language meaning |
|---|---|
| Inheritance | A way for a class to reuse another class's behaviour. |
| Base class / parent class | The class being inherited from, such as `Notifier`. |
| Subclass / child class | A class that inherits from another class, such as `EmailNotifier`. |
| Override | Replace a parent method with a new version in a subclass. |
| Polymorphism | Different object types can respond to the same method call in their own way. |
| Composition | One object contains or uses another object; a “has-a” relationship. |
| Dependency | Another object that a class needs to do its job. |
| `AlertService` | The class in today's task that sends an alert through a supplied `Notifier`. |

## Why inheritance and composition?

Inheritance is useful when two classes share the same general behaviour.

- Every notifier can `send(message)`.
- An email notifier sends an email.
- A console notifier prints to the console.

The shared idea is `send`. The specific behaviour is different. A base class lets us describe the shared interface, and each subclass supplies its own version of `send`.

Composition is useful when one object uses another object.

- An `AlertService` does not *become* a notifier.
- It *has* a notifier and asks it to send a message.

This is a **has-a** relationship. It keeps the alert logic separate from the delivery method.

## 1. Inheritance: `is-a`

Consider a simple example with animals:

```python
class Animal:
    def speak(self):
        return "Some sound"

class Dog(Animal):
    def speak(self):
        return "Woof"

class Cat(Animal):
    def speak(self):
        return "Meow"
```

`Dog(Animal)` means `Dog` inherits from `Animal`. `Dog` is an `Animal` with a more specific `speak` method. Replacing the parent method with a new version is called **overriding**.

```python
animals = [Dog(), Cat(), Animal()]

for animal in animals:
    print(animal.speak())
```

Predict the output:

```text
Woof
Meow
Some sound
```

This is polymorphism in action: the same call `animal.speak()` works for different object types and runs the appropriate version.

## 2. A base method that must be implemented

A base class often declares a method that subclasses are expected to override. A simple way to do that is to raise `NotImplementedError`.

```python
class Shape:
    def area(self):
        raise NotImplementedError("subclasses must implement area")

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side

print(Square(4).area())
```

Expected output: `16`.

If someone creates `Shape()` and calls `shape.area()`, Python raises `NotImplementedError`. That makes the missing implementation obvious. In today's task, `Notifier.send` plays the role of `Shape.area`.

## 3. Composition: `has-a`

Composition means one object stores or receives another object and uses it.

```python
class Owner:
    def __init__(self, pet):
        self.pet = pet

    def hear_pet(self):
        return self.pet.speak()

owner = Owner(Dog())
print(owner.hear_pet())
```

Expected output: `Woof`.

`Owner` does not inherit from `Dog`. It **has a** pet and uses that pet's `speak` method. The pet could be a `Dog`, a `Cat` or another object with `speak()`.

This is the same idea as `AlertService`: it **has a** `Notifier` and calls `send(message)`.

## 4. Why this matters for `AlertService`

Compare two designs.

**Rigid design:** `AlertService` creates its own email notifier.

```python
class AlertService:
    def alert(self, message):
        email = EmailNotifier()
        email.send(message)
```

This makes `AlertService` hard to test and hard to change. It cannot easily use a console notifier or a fake notifier.

**Flexible design:** `AlertService` receives a notifier.

```python
class AlertService:
    def __init__(self, notifier):
        self.notifier = notifier

    def alert(self, message):
        self.notifier.send(message)
```

Now the same `AlertService` can use any object that provides `send(message)`. The service depends on the general idea of a notifier, not on the details of email or console output.

## 5. Predict

Predict the output before running:

```python
class Report:
    def generate(self):
        raise NotImplementedError("subclasses must implement generate")

class TextReport(Report):
    def generate(self):
        return "Text report ready"

class SummaryReport(Report):
    def generate(self):
        return "Summary report ready"

def publish(report):
    print(report.generate())

publish(TextReport())
publish(SummaryReport())
```

Expected output:

```text
Text report ready
Summary report ready
```

What happens if we call `publish(Report())`? It raises `NotImplementedError` because the base class has no real implementation.

## Guided practice

This is practice, not a second required submission.

1. Write a base class `Vehicle` with a method `move()` that raises `NotImplementedError`.
2. Write `Bike(Vehicle)` and `Car(Vehicle)` subclasses that override `move()` with short messages.
3. Write a `Driver` class that receives a vehicle in `__init__` and has a method `travel()` that calls `self.vehicle.move()`.
4. Create a `Driver(Bike())` and a `Driver(Car())` and call `travel()` on both.
5. Explain in one sentence why `Driver` uses composition instead of inheritance.

## Mandatory core task — Notification classes

Create `notifications.py` in your Day 12 project folder.

Required design:

- `Notifier` is the base class.
- `Notifier` defines `send(self, message)`. It should raise `NotImplementedError` if a subclass does not override it.
- `EmailNotifier(Notifier)` overrides `send(self, message)`.
- `ConsoleNotifier(Notifier)` overrides `send(self, message)`.
- `AlertService` receives a notifier object when it is created and stores it.
- `AlertService.alert(self, message)` calls the notifier's `send(message)`.
- Add a demonstration that runs the same `AlertService` behaviour with both notifier types.

Output contract for the demo:

```text
Email: Server room temperature is high
Console: Server room temperature is high
```

The exact message in your demo can be different, but both notifiers must show that they received the same alert message.

### Safety boundary

`EmailNotifier` is a simulation only. Print a line beginning with `Email:`; do not import email libraries, connect to a mail server or use credentials. The workbook explicitly says no real email is sent.

### Required checks

- Both notifier classes inherit from `Notifier`.
- Both override `send`.
- `AlertService` receives a notifier instead of creating one internally.
- The demo shows the same service logic working with both notifier implementations.
- The program runs from the Day 12 folder with `python3 notifications.py`.

Full instructions are in [Day 12 — Notification OOP](../../../labs/python-foundations/day-12-notifier-oop.md).

## Debugging guidance

| Problem | Likely cause | What to check |
|---|---|---|
| `NotImplementedError` when sending | A subclass did not override `send`, so the base method is running. | Check that `EmailNotifier` and `ConsoleNotifier` both define `send`. |
| `TypeError: ... missing ... argument` | `send` was called without `message`, or a subclass defined the wrong parameter count. | Check `def send(self, message):` and the call `send(message)`. |
| `AttributeError: ... has no attribute 'send'` | `AlertService` received an object that is not a notifier, or the attribute name is misspelt. | Check what was passed to `AlertService(...)`. |
| `NameError` for `Notifier` | The class is used before it is defined, or the name is misspelt. | Define the base class before subclasses. |
| `TypeError` when creating `AlertService` | The constructor expects a notifier argument that was not supplied. | Call `AlertService(ConsoleNotifier())`, not `AlertService()`. |
| Inheritance seems absent | The subclass definition forgot `(Notifier)`. | Check `class ConsoleNotifier(Notifier):`. |
| Email code tries to connect to a server | The optional simulation boundary was crossed. | Replace network code with a printed `Email:` line. |

## Common mistakes

- Forgetting `(Notifier)` in a subclass definition.
- Forgetting `self` in `send(self, message)` or `__init__(self, notifier)`.
- Having `AlertService` create its own notifier instead of receiving one.
- Making `AlertService` inherit from `Notifier` instead of using composition.
- Forgetting to call `self.notifier.send(message)` inside `alert`.
- Forgetting to override `send` in one subclass.
- Sending a real email or using credentials.
- Hard-coding one notifier type inside `AlertService`.

## Expected evidence

Save in your individual journey repository:

- `notifications.py`;
- terminal output showing the console example with both notifier implementations;
- a short explanation of inheritance, overriding and composition;
- a labelled optional `FakeNotifier` note if you try the extension.

Gate G2 will review this evidence using [Gate 12](../../../assessments/gate-12-functions-modules-oop.md).

## Completion criteria

- [ ] `Notifier` is a base class with a `send` method that raises `NotImplementedError`.
- [ ] `EmailNotifier` and `ConsoleNotifier` inherit from `Notifier` and override `send`.
- [ ] `AlertService` receives a `Notifier` and calls its `send` method.
- [ ] `python3 notifications.py` runs successfully.
- [ ] The demo shows the same alert through both notifier implementations.
- [ ] No real email or network connection is used.
- [ ] I can explain inheritance, method overriding and composition in my own words.

## Optional practice

Only after the core task works and you can explain it:

- Add `FakeNotifier(Notifier)` that stores messages in a list or counts how many times `send` was called. Verify the count in a small test.
- Add a third notifier type such as `FileNotifier` that only appends text to a local practice file. Keep it clearly optional and use a disposable file.
- Explain why adding a new notifier subclass does not require changing `AlertService`.

## Good to know

- Python supports multiple inheritance, but it is not needed or expected in this task.
- `isinstance(console, Notifier)` can check whether an object belongs to a class family. You do not need it for the core task.
- `AlertService` depends on a simple method contract: an object with `send(message)`. This makes testing and changing delivery methods easier later.

## Explore later

- Abstract base classes with the `abc` module.
- Protocols and duck typing.
- Dataclasses and `@property`.
- Dependency injection in larger applications.

## Check your understanding

1. What is inheritance?
2. What does overriding mean?
3. Why does `EmailNotifier` inherit from `Notifier`?
4. What relationship does composition describe?
5. Why does `AlertService` receive a notifier instead of creating one?
6. What happens if a subclass forgets to override `send`?
7. Why is using the same `AlertService` with two notifiers an example of polymorphism?
8. Why is no real email sent in this exercise?
