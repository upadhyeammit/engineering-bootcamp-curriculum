# Lesson 05 — Collections and Dictionaries

## Workbook alignment
- **Day:** 5
- **Mandatory core task:** Build a dictionary phonebook with add, find and update operations.
- **Prerequisites:** Variables, conditions, loops and basic strings from Days 1–4.
- **Scope boundary:** Do not use functions or classes yet; functions are introduced on Day 7.

## Learning objectives
By the end, I can explain why programs use collections, distinguish lists/tuples/sets/dictionaries, add and update dictionary entries, and handle a missing key.

## New words
| Term | Plain-language meaning |
|---|---|
| Collection | One object that holds several values |
| List | An ordered collection accessed by position |
| Tuple | An ordered collection usually treated as fixed |
| Set | A collection of unique values |
| Dictionary | A collection of key/value pairs |
| Key | The name used to look up a dictionary value |

## 1. Lists
~~~python
subjects = ["Python", "Linux", "SQL"]
print(subjects[0])
subjects.append("Networking")
print(subjects)
~~~
List positions start at zero. Use a list when order matters or when you need to keep several items.

## 2. Tuples and sets
~~~python
screen_size = (1920, 1080)
completed_subjects = {"Python", "Linux", "Python"}
print(completed_subjects)
~~~
A tuple is useful for a small group of values treated as one record. A set stores unique values.

## 3. Dictionaries
A dictionary maps a key to a value:
~~~python
phonebook = {"Asha": "9876500001", "Ravi": "9876500002"}
print(phonebook["Asha"])
print(phonebook.get("Meera", "Not found"))
~~~
Use the in operator to check whether a key exists. Assignment adds a new key or updates an existing value:
~~~python
if "Asha" in phonebook:
    phonebook["Asha"] = "9876500099"
phonebook["Meera"] = "9876500003"
~~~

## Predict
~~~python
scores = {"Asha": 80, "Ravi": 65}
scores["Meera"] = 90
scores["Asha"] = 85
print(scores.get("Asha"))
print(scores.get("Kabir", "Not found"))
~~~
Write down the expected output before running the code.

## Guided practice
Create a dictionary named devices with two device names and their operating systems. Add a third device, update one value and look up a name that is not present. This prepares the core task; it is not a second deliverable.

## Mandatory core task — Phonebook
**Task:** Build a small phonebook using a dictionary. It must support adding, finding and updating a contact.

**Deliverable:** phonebook.py

**Acceptance criteria:**
- Add a new name and phone number.
- Find an existing name and display its number.
- Update an existing name's number.
- Handle a missing name without crashing; print a clear “not found” message.
- Decide what happens if the same name is added twice and explain that choice.

Start with direct dictionary operations. A menu-driven program is optional; do not use functions or classes yet.

## Good to know
Dictionary keys are unique. Use a list when position/order matters and a dictionary when a key-based lookup is useful.

## Optional practice
Add a loop-based menu after the basic operations work. Explore nested dictionaries later.

## Common mistakes
- Accessing a missing key without checking it.
- Confusing a key with its value.
- Expecting a set to preserve duplicates.
- Using a list index when a dictionary key is required.

## Check your understanding
1. When is a dictionary more useful than a list?
2. What happens when an existing key is assigned a new value?
3. What does get() do when a key is missing?
4. Why are dictionary keys unique?
