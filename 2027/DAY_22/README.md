# LeetCode Practice – Day 22

**Date:** 1 January 2027  
**Language:** Python  
**Level:** Beginner  
**Topics:** Loops, Sum, Counting, Functions, Modulo Operator, Multiplication Tables  
**Total Marks:** 30  
**Final Score:** 30/30  
**Percentage:** 100%

---

## Day 22 Summary

Day 22 focused on strengthening Python fundamentals through three beginner-level exercises.

| Question | Problem | Score |
|---|---|---:|
| Q1 | Sum of All Elements | 10/10 |
| Q2 | Count Even and Odd Numbers | 10/10 |
| Q3 | Multiplication Table | 10/10 |
| **Total** | | **30/30** |

**Correction Attempts:** 0

---

## Q1 – Sum of All Elements

**Score:** 10/10  
**Correction Attempts:** 0  
**Status:** Completed

### Requirements
1. Accept the number of elements.
2. Accept integer inputs.
3. Use a `for` loop to calculate the sum.
4. Display the total sum.
5. Handle invalid integer inputs using `try-except`.
6. Do not use the built-in `sum()` function.

### Logic

- Initialize the total as `0`.
- Visit every element using a `for` loop.
- Add each element to the running total.
- Return the total using `return`.

### Important Code

```python
def find_sum():
    sum_of_list = 0

    for i in lst:
        sum_of_list += i

    return sum_of_list
```

### Concepts Learned
- Accumulator variables.
- `for` loops.
- `+=` operator.
- Functions and return values.
- List iteration.

**Result: 10/10**

---

## Q2 – Count Even and Odd Numbers

**Score:** 10/10  
**Correction Attempts:** 0  
**Status:** Completed

### Requirements
1. Accept the number of elements.
2. Accept integer inputs.
3. Use a loop to check each number.
4. Count even numbers.
5. Count odd numbers.
6. Display both counts.
7. Handle invalid integer inputs using `try-except`.

### Logic

- Initialize two counters: `even` and `odd`.
- Visit every number in the list.
- Use `% 2` to check whether a number is even or odd.
- Increase the appropriate counter.
- Return both counters.

### Important Code

```python
def find_list():
    even = 0
    odd = 0

    for i in lst:
        if i % 2 == 0:
            even += 1
        else:
            odd += 1

    return even, odd
```

### Concepts Learned
- Counter variables.
- `if-else` conditions.
- Modulo operator `%`.
- Returning multiple values.
- Multiple variable assignment.

Example:

```python
even_list, odd_list = find_list()
```

**Result: 10/10**

---

## Q3 – Multiplication Table

**Score:** 10/10  
**Correction Attempts:** 0  
**Status:** Completed

### Requirements
1. Accept an integer from the user.
2. Use a `for` loop.
3. Display the multiplication table from 1 to 10.
4. Handle invalid integer inputs using `try-except`.

### Logic

- Accept an integer.
- Use `range(1, 11)` to generate numbers from 1 to 10.
- Multiply each number by the entered integer.
- Display the results using an f-string.

### Important Code

```python
for i in range(1, 11):
    print(f"{i}X{num}={i*num}")
```

### Concepts Learned
- `for` loops.
- `range()` function.
- Multiplication.
- F-strings.
- Input validation.

**Result: 10/10**

---

## Important Concepts Revision

### 1. Accumulator

An accumulator stores a running total.

```python
total = 0

for number in numbers:
    total += number
```

### 2. Counter

A counter tracks how many times something happens.

```python
count = 0

for number in numbers:
    if number > 0:
        count += 1
```

### 3. Modulo Operator

The `%` operator returns the remainder after division.

```python
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

### 4. Returning Multiple Values

Python functions can return multiple values.

```python
return even, odd

even_count, odd_count = find_list()
```

### 5. Range Function

```python
for i in range(1, 11):
    print(i)
```

This generates numbers from 1 to 10. The ending value 11 is excluded.

### 6. Input Validation

Using `try-except` prevents the program from crashing when the user enters invalid integer input.

---

## Day 22 Final Result

| Item | Result |
|---|---:|
| Q1 | 10/10 |
| Q2 | 10/10 |
| Q3 | 10/10 |
| **Final Score** | **30/30** |
| **Percentage** | **100%** |
| Correction Attempts | 0 |
| Questions Completed | 3/3 |

**Day 22 successfully completed with a perfect score.**