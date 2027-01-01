# DSA Lesson 01 — String Traversal and Counting

## Workbook alignment
- **Day:** 4
- **Mandatory core task:** Count vowels in text.
- **Prerequisites:** Python strings, variables, loops and basic string methods.
- **Scope boundary:** No regular expressions, advanced data structures or helper function required for the first solution.

## Learning objectives
I can visit each character in a string, normalise text to lowercase, maintain a counter, and test empty and mixed-case input.

## New words
| Term | Plain-language meaning |
|---|---|
| Traverse | Visit each item in a sequence |
| Counter | A number that tracks how many times something happened |
| Normalise | Convert input into a consistent form before comparing it |
| Case-insensitive | Treat uppercase and lowercase letters as equivalent |

## Mental model
Imagine reading a sentence from left to right with a tally counter. For every character, ask whether it is one of the five vowels. If it is, increase the counter by one.

## Demonstration
~~~python
text = "Hello World"
normalised_text = text.lower()
vowels = "aeiou"
count = 0

for character in normalised_text:
    if character in vowels:
        count = count + 1

print(count)
~~~
Predict the output before running the code. Trace the counter when a vowel is found.

## Mandatory core task — Count vowels
Create count_vowels.py. Read or define a text value, convert it to lowercase, visit each character and count a, e, i, o and u.

**Acceptance criteria:**
- Count all five vowels.
- Treat uppercase and lowercase vowels the same.
- Empty text produces zero.
- Explain the loop and counter update.

| Input | Expected count |
|---|---:|
| empty text | 0 |
| Hello World | 3 |
| AEIOU | 5 |
| rhythm | 0 |

## Good to know
A simple scan takes time proportional to the number of characters.

## Optional practice
Count spaces, digits or occurrences of one chosen letter.

## Explore later
Two pointers, hash maps, regular expressions and advanced string algorithms come later.

## Common mistakes
- Forgetting to convert to lowercase.
- Resetting the counter inside the loop.
- Counting a character more than once.
- Not checking the expected answer for a test input.

## Check your understanding
1. Why convert the text to lowercase?
2. What does the counter represent?
3. Why initialise the counter before the loop?
4. What happens for empty input?
