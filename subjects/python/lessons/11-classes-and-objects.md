# Lesson 11 — Classes and Objects

## Workbook alignment

- **Day:** 11
- **Block:** A — Learn and explain (supporting Python concept)
- **Prerequisites:** Functions and return values (Day 7); arguments and scope (Day 8); lists and dictionaries (Day 5); exceptions overview (Day 10).
- **Today's mandatory core task:** DSA Day 11 — Two Sum. See [DSA Lesson 03](../../dsa/lessons/03-two-sum.md) and the [Day 11 lab](../../../labs/dsa/day-11-two-sum.md).
- **Status of this lesson:** This lesson supports the scheduled Python Block A learning and prepares Day 12. It does not add a second mandatory deliverable today.
- **Optional main-lab exercise:** `bank_account.py` is optional practice. Complete it only after the Two Sum core task works and you can explain it.
- **Scope boundary:** Today covers class syntax, instance objects, methods and class versus instance variables. Inheritance is deliberately left for Day 12.

## Learning objectives

By the end of this lesson, I can:

- explain why a class is useful;
- define a class with an initializer and methods;
- create objects from a class;
- use `self` to access an object's data;
- distinguish instance variables from class variables;
- read common class-related error messages.

## New words

| Word | Plain-language meaning |
|---|---|
| Class | A blueprint or template for making objects of one kind. |
| Object | One actual value created from a class. |
| Instance | Another word for one object created from a class. |
| Attribute | A value stored on an object, such as `book.title`. |
| Method | A function defined inside a class that works with an object. |
| `__init__` | The initializer method that runs when an object is created. |
| `self` | The name for the current object inside a method. |
| Instance variable | Data that belongs to one particular object. |
| Class variable | Data shared by the class and normally used as a default for all objects. |

## Why classes?

Functions group instructions. A class groups **related data and the functions that work with that data**.

For example, a book has a title, an author and a number of pages. Instead of keeping three separate dictionaries or lists for every book, you can create a `Book` object that stores its own data and has methods such as `is_long()` or `describe()`.

For naive readers, a simple rule is:

- a **function** answers “what can I do with these values?”;
- a **class** describes “what kind of thing is this, and what can it do?”.

## 1. Defining a class and creating objects

```python
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

first_book = Book("Python Basics", 180)
second_book = Book("Linux Notes", 240)

print(first_book.title)
print(second_book.title)
```

Predict the output:

```text
Python Basics
Linux Notes
```

`class Book:` defines the blueprint. `__init__` runs when `Book(...)` is called. `self.title = title` stores the title on that particular object. `first_book` and `second_book` are two separate objects.

## 2. Methods

A method is a function defined inside a class. Its first parameter is `self`.

```python
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def describe(self):
        print(self.title, "has", self.pages, "pages")

book = Book("Python Basics", 180)
book.describe()
```

Expected output:

```text
Python Basics has 180 pages
```

When you call `book.describe()`, Python automatically passes `book` as `self`. You do not write `self` in the call.

A method can return a value instead of printing it:

```python
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def is_long(self):
        return self.pages > 200

book = Book("Linux Notes", 240)
print(book.is_long())
```

Expected output: `True`.

## 3. Changing an object's data

Attributes can be changed through methods or directly. Prefer methods when there is a rule to enforce.

```python
class Counter:
    def __init__(self):
        self.value = 0

    def add_one(self):
        self.value = self.value + 1

counter = Counter()
counter.add_one()
counter.add_one()
print(counter.value)
```

Expected output: `2`.

Each `Counter()` starts with its own `value = 0`. Two counters do not share the same value.

## 4. Instance variables versus class variables

An **instance variable** is stored on one object. A **class variable** is stored on the class and shared unless an object overrides it.

```python
class Book:
    kind = "printed material"

    def __init__(self, title):
        self.title = title

first = Book("Python Basics")
second = Book("Linux Notes")

print(first.title, first.kind)
print(second.title, second.kind)
```

Expected output:

```text
Python Basics printed material
Linux Notes printed material
```

`title` is different for each object; `kind` is a shared default. Keep class variables simple and avoid changing them accidentally through an object. Prefer instance variables for values that belong to one object.

## 5. `self` is the current object

Inside a method, `self` refers to the object on which the method was called.

```python
class Greeter:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print("Hello,", self.name)

Greeter("Asha").greet()
Greeter("Ravi").greet()
```

Expected output:

```text
Hello, Asha
Hello, Ravi
```

`self.name` is different for each object even though the method code is the same.

## 6. Predict

Predict the output before running:

```python
class Laptop:
    category = "computer"

    def __init__(self, brand, ram_gb):
        self.brand = brand
        self.ram_gb = ram_gb

    def has_enough_ram(self):
        return self.ram_gb >= 8

first = Laptop("Dell", 16)
second = Laptop("HP", 4)

print(first.brand, first.category)
print(first.has_enough_ram())
print(second.brand, second.has_enough_ram())
```

Expected output:

```text
Dell computer
True
HP False
```

Notice that `has_enough_ram` uses `self.ram_gb`, so it sees a different value for each object.

## Guided practice

This is practice, not a required submission.

1. In a scratch file, define a `Movie` class with `title` and `minutes` attributes.
2. Add a method `summary()` that prints `title` and `minutes`.
3. Create two different `Movie` objects and call `summary()` on each.
4. Add a method `is_short()` that returns `True` when `minutes < 90`.
5. Predict and then test what happens when you call `Movie.summary()` without an object.

## Optional main-lab exercise — Bank account

Only after the Day 11 Two Sum core task works and is explained, you may build `bank_account.py` as optional practice.

Create a class:

```python
class BankAccount:
    def __init__(self, owner, opening_balance=0):
        ...
```

Requirements:

- `owner` stores the account holder's name.
- `opening_balance` defaults to `0` and is stored as the starting balance.
- `deposit(amount)` adds a positive amount and rejects zero or negative amounts.
- `withdraw(amount)` subtracts a positive amount, rejects zero or negative amounts, and rejects amounts greater than the available balance.
- Use `raise ValueError("clear message")` for invalid amounts or insufficient funds.
- Add a small `if __name__ == "__main__":` demo.

For this optional exercise, `balance` can be a normal instance attribute read as `account.balance`. You do not need a Python `@property` decorator today; decorators are outside the current scope.

Suggested optional checks:

| Action | Expected result |
|---|---|
| Create `BankAccount("Asha", 100)` | `account.balance` is `100` |
| `account.deposit(50)` | balance becomes `150` |
| `account.withdraw(40)` | balance becomes `110` |
| `account.withdraw(500)` | raises `ValueError` |
| `account.deposit(-10)` | raises `ValueError` |
| `account.withdraw(0)` | raises `ValueError` |
| `account.withdraw(110)` | exact-balance withdrawal succeeds; balance becomes `0` |

This exercise is optional and does not replace the Two Sum core task.

## Debugging guidance

| Error | Likely cause | What to check |
|---|---|---|
| `TypeError: ... __init__() missing ... positional argument` | You created an object without all required initializer values. | Check the values passed to `ClassName(...)`. |
| `AttributeError: 'Book' object has no attribute ...` | An attribute name is misspelt or was never assigned. | Check the spelling in `__init__` and in the method. |
| `NameError: name 'self' is not defined` | A method parameter list is missing `self`. | Add `self` as the first parameter of each instance method. |
| `TypeError: ... missing 1 required positional argument: 'self'` | You called a method on the class instead of an object, or forgot the object. | Create an object and call `object.method(...)`. |
| `TypeError: ... takes 1 positional argument but 2 were given` | You wrote `self` in the call or passed an unexpected extra value. | Compare the call with the method definition. |

Read the class and method name in the traceback. Python usually identifies the exact method and argument count that did not match.

## Common mistakes

- Forgetting `self` as the first parameter of a method.
- Using `title` instead of `self.title` inside a method.
- Creating a class but never creating an object from it.
- Calling `book.describe` instead of `book.describe()`.
- Defining `__init__` with the wrong number of underscores.
- Forgetting that each object has its own instance variables.
- Trying to use methods before defining the class in the file.
- Using inheritance today; it is introduced on Day 12.

## Expected evidence

There is no separate required artifact for this supporting lesson. Evidence for Day 11 is the Two Sum core task.

If you complete the optional `bank_account.py` exercise, keep it clearly labelled as optional in your journey repository.

## Completion criteria

- [ ] I can define a class with `__init__`.
- [ ] I can create more than one object from the same class.
- [ ] I can store data on `self` and read it in a method.
- [ ] I can explain why `self` is needed.
- [ ] I can distinguish an instance variable from a class variable.
- [ ] Day 11’s mandatory Two Sum core task is complete.

## Optional practice

- Add a `Book.is_long()` method and test it on two books.
- Create a `Student` class with a name and a list of marks.
- Predict the difference between changing an instance attribute and changing a class variable.

## Explore later

- Inheritance and method overriding (Day 12).
- Composition and polymorphism (Day 12).
- `@property`, class methods, static methods and data classes.
- Special methods such as `__str__` and `__repr__`.

## Check your understanding

1. What is the difference between a class and an object?
2. When does `__init__` run?
3. What does `self` refer to inside a method?
4. Why does each object get its own instance variables?
5. What is the difference between an instance variable and a class variable?
6. Why do we call `book.describe()` rather than `book.describe`?
