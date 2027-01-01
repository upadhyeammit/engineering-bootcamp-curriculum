# Day 5 Lab — Dictionary Phonebook

## Workbook alignment
- **Day:** 5
- **One mandatory core task:** Build a dictionary phonebook with add, find and update operations.
- **Read first:** subjects/python/lessons/05-collections-and-dictionaries.md
- **Optional today:** Menu improvements and extra collection examples are reinforcement.

## Goal
Use a dictionary to associate each person's name with a phone number.

## Requirements
1. Start with an empty dictionary named phonebook.
2. Add a contact using a name as the key and phone number as the value.
3. Find a contact and display the number.
4. Update the number for an existing contact.
5. Handle a missing name without crashing.
6. Decide what happens if a name is added more than once.

## Build in small steps
First create the dictionary and add one contact. Next look up that contact. Then update the value and look it up again. Finally try a name that is not present.

A simple first version can use direct dictionary operations. A menu-driven program is optional; do not let menu design distract from learning how dictionaries work.

## Example behaviour
~~~text
Added: Asha
Asha -> 9876500001
Updated: Asha
Asha -> 9876500099
Meera -> Not found
~~~
Use your own test numbers; do not store real personal contact details in a public repository.

## Verification
- Add a new contact.
- Find the contact.
- Update its phone number.
- Try a missing name.
- Try adding a duplicate name and show the policy selected.

## Evidence
Save phonebook.py and a short explanation of why a dictionary is suitable for name-to-number lookup.

## Definition of done
All required operations work, missing names are handled clearly, and the learner can explain the dictionary key/value relationship.

## Optional practice
Add a loop-based menu after the basic operations work. Functions and classes are not required today.
