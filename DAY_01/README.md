# LeetCode – Day 1

**Date:** 7 December 2026  
**Language:** Python  
**Difficulty:** Beginner  
**Status:** Completed  
**Score:** 29/30 (96.7%)

## Objective

Practise Python fundamentals through practical problem-solving challenges aligned with the Tech Mastery programme.

## Questions Completed

### Q1 – Even or Odd Counter

**Difficulty:** Easy  
**Score:** 10/10

**Concepts practised:**
- Lists
- For loops
- If-else conditions
- Modulus operator
- Counting variables
- Functions
- Exception handling

**Task:** Accept numbers from the user and count how many are even and odd.

**Mistakes and lessons:**
- An invalid input can leave a variable undefined.
- Use while loops to retry invalid inputs.
- Retry invalid list elements instead of silently skipping them.

**Result:** Successfully completed.

### Q2 – Student Marks Analyzer

**Difficulty:** Easy  
**Score:** 9/10

**Concepts practised:**
- Dictionaries
- Key-value pairs
- User input
- Arithmetic operations
- Average calculation
- Conditional statements
- Exception handling
- f-strings

**Task:** Store student details, calculate total and average marks, and determine pass or fail.

**Mistake identified:**

Incorrect nested quotation marks in an f-string:

```python
print(f'Student : {dic['name']}')
```

**Correction:**

```python
print(f"Student : {dic['name']}")
```

**Lesson:** Choose quotation marks carefully when accessing dictionary keys inside f-strings.

**Result:** Successfully completed after correction.

### Q3 – Product Inventory Checker

**Difficulty:** Easy–Medium  
**Score:** 10/10

**Concepts practised:**
- Dictionaries
- Loops
- Conditional statements
- Counting
- User input
- Exception handling

**Task:** Accept product quantities and identify products that are in stock or out of stock.

**Mistakes and lessons:**
- Negative quantities should be rejected.
- `elif` can make mutually exclusive conditions clearer.
- Business rules should be validated, not just data types.

**Result:** Successfully completed.

## Daily Performance

| Question | Score |
|---|---:|
| Q1 – Even or Odd Counter | 10/10 |
| Q2 – Student Marks Analyzer | 9/10 |
| Q3 – Product Inventory Checker | 10/10 |
| **Total** | **29/30** |

**Achievement: 96.7%**

## Mistake Journal

| Mistake | Learning |
|---|---|
| Undefined variable after invalid input | Validate inputs before using variables |
| Invalid elements skipped | Retry invalid input |
| Incorrect f-string quotation | Manage nested quotation marks |
| Negative quantities accepted | Validate business rules |

## Skills Strengthened

- Problem decomposition
- Logical thinking
- Python dictionaries and lists
- Loops and conditions
- Input validation
- Exception handling
- Debugging
- Writing interactive programs

## Connection to Tech Mastery

This day's challenges reinforced concepts learned through Day 11 of the Programming Language Tech Mastery programme.

No advanced concepts outside the completed syllabus were required.

## Final Reflection

Day 1 demonstrated the ability to combine multiple Python fundamentals into practical programs.

The main lesson was that writing code is not enough. A reliable program must also handle invalid input and unexpected situations.

**Next: LeetCode Day 2**