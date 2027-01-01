# LeetCode Practice – Day 21

**Date:** 31 December 2026  
**Language:** Python  
**Topics:** Linear scanning, finding minimum/maximum values, distinct elements, and tracking indices  
**Total Marks:** 30  
**Final Score:** 29/30  
**Percentage:** 96.67%

---

## Day 21 Summary

Day 21 focused on finding the largest, second-largest distinct, smallest, and second-smallest distinct values in a list. The solutions used loops and comparisons rather than built-in sorting or searching methods.

| Question | Problem | Original Score | Correction Attempts | Final Score |
|---|---|---:|---:|---:|
| Q1 | Find the largest element and its index | 10/10 | 0 | 10/10 |
| Q2 | Find the second-largest distinct element and its index | 10/10 | 0 | 10/10 |
| Q3 | Find the smallest and second-smallest distinct elements and their indices | 8/10 | 1 | 9/10 |
| **Total** | | **28/30** | **1** | **29/30** |

**Final percentage:** 29 ÷ 30 × 100 = **96.67%**

---

## Q1 – Find the Largest Element and Its Index

**Score:** 10/10  
**Correction attempts:** 0  
**Status:** Completed

### Requirements

1. Accept the number of elements.
2. Accept integer elements from the user.
3. Find the largest element using a loop.
4. Track the index of the largest element.
5. Display the largest element and its index.
6. Handle invalid integer inputs using `try-except`.

### Logic used

- Start by assuming the first list element is the largest.
- Store its index as `0`.
- Visit every element in the list.
- If an element is greater than the current largest value, update both the largest value and its index.
- Print the final largest value and index.

### Important code snippet

```python
large = lst[0]
index = 0

for i in range(len(lst)):
    if lst[i] > large:
        large = lst[i]
        index = i

print(f"Largest Number: {large} at index: {index}")
```

### Teacher's review

The solution correctly finds the largest value and tracks its index. When the largest value appears more than once, this code reports the first occurrence because it updates only when it finds a strictly greater value.

**Result: 10/10**

---

## Q2 – Find the Second-Largest Distinct Element

**Score:** 10/10  
**Correction attempts:** 0  
**Status:** Completed

### Requirements

1. Accept the number of elements.
2. Accept integer elements from the user.
3. Find the largest element.
4. Find the second-largest element that is distinct from the largest.
5. Display the second-largest element and its index.
6. If no distinct second-largest element exists, display an appropriate message.
7. Handle invalid integer inputs using `try-except`.

### Logic used

The solution uses two passes through the list:

**First pass:**
- Find the largest value.

**Second pass:**
- Ignore every value equal to the largest.
- Among the remaining values, find the greatest one.
- Store its index.
- If no such value exists, report that there is no distinct second-largest element.

### Important code snippet

```python
large = lst[0]

for i in range(n):
    if lst[i] > large:
        large = lst[i]

second = None

for i in range(n):
    if lst[i] != large and (second is None or lst[i] > second):
        second = lst[i]
        index = i
```

### Teacher's review

The algorithm correctly handles duplicate largest values. For example, in `[10, 20, 20, 30]`, it identifies `20` as the second-largest distinct value.

The submitted code also contained an unused variable, `c = 0`. This did not affect the result and was not a stated requirement failure, so no marks were deducted.

**Result: 10/10**

---

## Q3 – Find the Smallest and Second-Smallest Distinct Elements

**Original score:** 8/10  
**Correction attempts:** 1  
**Correction penalty:** 1 mark  
**Final score:** 9/10  
**Status:** Completed after correction

### Requirements

1. Accept the number of elements.
2. Accept integer elements from the user.
3. Find the smallest element.
4. Find the second-smallest distinct element.
5. Display both elements and their indices.
6. If no distinct second-smallest element exists, display the required message.
7. Handle invalid integer inputs using `try-except`.
8. Do not use `sort()`, `sorted()`, `min()`, or `index()`.

### Logic used

**First pass:**
- Assume the first element is the smallest.
- Compare every element with the current smallest value.
- When a smaller value is found, update the smallest value and its index.

**Second pass:**
- Ignore values equal to the smallest value.
- Find the smallest value among the remaining elements.
- Store its index.
- If no distinct value exists, display the no-second-smallest message.

### Important code snippet

```python
small = lst[0]
io = 0

for i in range(n):
    if lst[i] < small:
        small = lst[i]
        io = i

second = None

for i in range(n):
    if lst[i] != small and (second is None or lst[i] < second):
        second = lst[i]
        index = i
```

### Original mistakes

The algorithm itself was correct. The two issues were incorrect output labels.

**Mistake 1 – Incorrect no-result message**

Original:

```python
print("No distinct second largest element found.")
```

Corrected:

```python
print("No distinct second smallest element found.")
```

**Mistake 2 – Incorrect result label**

Original:

```python
print(f"Second largest: {second} at {index}")
```

Corrected:

```python
print(f"Second smallest: {second} at {index}")
```

### Correction record

| Attempt | Changes | Result | Mark deduction |
|---|---|---|---:|
| 1 | Corrected both output messages | Successful | 1 |

The corrected program was accepted. The original 8/10 was restored to 10/10 for the corrected requirements, then the one-mark correction penalty was applied.

**Calculation:** 8 + 2 − 1 = **9/10**

---

## Concepts Practised

- Finding the maximum value in a list.
- Finding the minimum value in a list.
- Tracking the index of a value.
- Finding the second-largest distinct value.
- Finding the second-smallest distinct value.
- Using `None` to represent a value that has not yet been found.
- Using two passes through a list.
- Handling invalid integer input with `try-except`.
- Understanding the difference between a value and its index.
- Handling duplicate values when searching for distinct second-place values.

## Learning Notes

### Why use `None`?

In Q2 and Q3, `second = None` means that a second distinct value has not been found yet.

This condition:

```python
second is None or lst[i] > second
```

allows the first valid candidate to be stored. Later candidates are compared with it.

For the second-smallest problem, the comparison changes to:

```python
second is None or lst[i] < second
```

### Why use two loops?

The first loop identifies the largest or smallest value. The second loop ignores that extreme value and searches for the next distinct value.

This makes the logic easier to understand and prevents duplicate copies of the extreme value from being incorrectly selected as the second distinct value.

---

## Day 21 Final Result

| Item | Result |
|---|---:|
| Q1 | 10/10 |
| Q2 | 10/10 |
| Q3 | 9/10 |
| **Final score** | **29/30** |
| **Percentage** | **96.67%** |
| Correction attempts used | 1 |
| Questions completed | 3/3 |

**Day 21 successfully completed.**
w