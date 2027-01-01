# Day 4 Lab — Count Vowels

## Workbook alignment
- **Day:** 4
- **One mandatory core task:** Count vowels in text.
- **Read first:** subjects/dsa/lessons/01-string-traversal-and-counting.md
- **Optional today:** Palindrome and email-format examples are not part of this core task.

## Goal
Write a Python program that counts a, e, i, o and u regardless of letter case.

## Steps
1. Create ~/engineering/day04.
2. Create count_vowels.py.
3. Start with text such as “Hello World”.
4. Convert the text to lowercase.
5. Create a counter and initialise it to zero.
6. Visit each character with a for loop.
7. If the character is a vowel, increase the counter.
8. Print the final count.

Do not use regular expressions. Write your own version using the lesson's demonstration as a guide.

## Test cases
| Input | Expected count |
|---|---:|
| empty text | 0 |
| Hello World | 3 |
| AEIOU | 5 |
| rhythm | 0 |

## Hints
- Convert once before the loop.
- Keep the counter outside the loop.
- A space or punctuation mark is not a vowel.

## Evidence
Save count_vowels.py in the learner's journey repository. Add a short note explaining lowercase normalisation and the counter update.

## Definition of done
The program passes all four tests and the learner can explain each step without reading a copied solution.

## Optional practice
Count spaces or digits in a separate experiment. These are not additional required deliverables.
