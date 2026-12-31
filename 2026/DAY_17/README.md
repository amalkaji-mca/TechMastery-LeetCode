# Day 17 – Python Practice

**Date:** 25 December 2026  
**Language:** Python  
**Total Score:** 26/30  
**Percentage:** 86.67%

## Daily Results

| Question | Topic | Original Score | Correction Penalty | Final Score |
|---|---|---:|---:|---:|
| Q1 | Student Marks Statistics | 7/10 | -1 | 9/10 |
| Q2 | Student Ranking System | 7/10 | 0 | 7/10 |
| Q3 | Python Variables | 10/10 | 0 | 10/10 |
| **Total** | | | | **26/30** |

---

## Question 1 – Student Marks Statistics

**Final Score: 9/10**

### Requirements
- Accept student names and marks.
- Store records in a nested list.
- Create `calculate_statistics(students)`.
- Calculate total, average, highest and lowest marks.
- Find the names of the highest and lowest scorers.
- Use loops and conditions.
- Return all results and display them outside the function.

### Initial Submission

Original function signature:

```python
def calculate_statistics(students, n):
```

Initial highest and lowest values:

```python
h = 0
nh = ''

s = 100
ns = ''
```

### Initial Deductions

| Issue | Deduction | Reason |
|---|---:|---|
| Extra function parameter | -1 | Required exactly one parameter: `students`. |
| Highest initialized to 0 | -1 | Could leave the highest student's name empty if all marks are 0. |
| Lowest initialized to 100 | -1 | Could leave the lowest student's name empty if all marks are 100. |
| **Original Score** | **7/10** | |

### Correction Attempt 1

Corrected function signature:

```python
def calculate_statistics(students):
```

Corrected initialization:

```python
h = students[0][1]
nh = students[0][0]

s = students[0][1]
ns = students[0][0]
```

The corrected solution fixed all three issues.

**Correction penalty:** -1 mark, as agreed in the grading rules.

**Final Q1 Score: 9/10**

---

## Question 2 – Student Ranking System

**Score: 7/10**

### Requirements
- Accept student names and marks.
- Store records in a nested list.
- Sort students by marks in descending order.
- Students with equal marks must share the same rank.
- The next rank must be skipped after a tie.
- Return and display the ranked list.

### Submitted Code

```python
def rank_students(students):
    students.sort(key=lambda x: x[1])
    return students
```

Displaying students in descending order:

```python
c = 1

for i in range(n-1, -1, -1):
    print(f"{c}\t\t{lst[i][0]}\t\t{lst[i][1]}")
    c += 1
```

### Evaluation

| Requirement | Result |
|---|---|
| Sort students by marks | Correct |
| Display descending order | Correct |
| Return sorted list | Correct |
| Share ranks for equal marks | Not implemented |
| Skip rank after ties | Not implemented |

**Deduction: -3 marks**

Reason: Equal-mark students were not assigned shared ranks, and subsequent ranks were not skipped.

**Final Q2 Score: 7/10**

Note: The original sorting question was initially withdrawn because sorting had not yet been taught. The submitted code was subsequently evaluated against its original requirements. No additional code submission or correction attempt was required.

---

## Question 3 – Python Variables

**Score: 10/10**

### Requirements
- Create variables for name, age, course and college.
- Accept values from the user.
- Display all four variables.
- Use simple variable assignment and `print()`.

### Submitted Code

```python
name = input("Enter your name:")

while 1:
    try:
        age = int(input("Enter your age:"))
    except ValueError:
        print("Age must be integer")
        continue
    else:
        if age < 0 or age > 130:
            print("Age must be 0 or more and not more than 130")
            continue
        else:
            break

course = input("Enter your course name:")
college = input("Enter your college name:")

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Course: {course}")
print(f"College: {college}")
```

### Evaluation

| Requirement | Result |
|---|---|
| Name variable | Correct |
| Age variable | Correct |
| Course variable | Correct |
| College variable | Correct |
| Display all values | Correct |

### Additional Work
- Used `try/except` for invalid integer input.
- Used `continue` to repeat invalid input.
- Used `break` to exit the loop.
- Validated age between 0 and 130.

No deductions.

**Final Q3 Score: 10/10**

---

## Day 17 – Final Summary

| Question | Score |
|---|---:|
| Q1 – Student Statistics | 9/10 |
| Q2 – Student Ranking | 7/10 |
| Q3 – Variables | 10/10 |
| **Total** | **26/30** |

**Percentage: 86.67%**

### Learning Notes
- Practised functions with nested lists.
- Practised calculating student statistics.
- Used Python sorting and lambda in an experimental solution.
- Practised variables and user input.
- Used exception handling and input validation.

### Teaching Improvement
Future questions must match the concepts already taught. New concepts should be explained before being used in an exercise. Do not assume that experimenting with a feature means it has been formally learned.

### Grading Record
- Q1: Original 7/10; one correction attempt; -1 correction penalty; final 9/10.
- Q2: 7/10; no correction attempts.
- Q3: 10/10; no correction attempts.
- Total: 26/30.

---

## Git Commands

```powershell
git add .
git commit -m "Complete LeetCode Day 17 – Python Practice"
git push
```
