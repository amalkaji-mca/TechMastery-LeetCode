# Day 8 – C Integer Arrays

**Date:** 20 December 2026  
**Language:** C  
**Category:** Arrays and Iteration  
**Status:** Completed  
**Score:** 30/30

## Objective

Understand how integer arrays store multiple values and practise processing array elements using loops and conditional statements.

## Questions and Results

| No. | Problem | Score | Status |
|---|---|---:|---|
| 1 | Read and Display Array Elements | 10/10 | Completed |
| 2 | Sum and Average of Array Elements | 10/10 | Completed |
| 3 | Largest and Smallest Element | 10/10 | Completed |
| | **Total** | **30/30** | **100%** |

## Concepts Practised

- Integer arrays
- Array declaration and initialization
- Array indexing
- Accessing elements using `ar[i]`
- Reading multiple values using loops
- `for` loops
- Accumulator variables
- Finding minimum and maximum values
- Integer and floating-point calculations
- Type conversion using `(float)`

## Problem Details

### 1. Read and Display Array Elements

**Task:** Accept the number of elements, store integers in an array and display all stored elements.

**Concepts:** Array declaration, indexing, input/output and loops.

**Result:** Successfully completed.

### 2. Sum and Average of Array Elements

**Task:** Read integers into an array, calculate their sum and find their average.

**Important expressions:**

```c
s += ar[i];
float avg = s / n;
```

**Concepts:** Array traversal, accumulation and floating-point calculations.

**Result:** Successfully completed.

### 3. Largest and Smallest Element

**Task:** Find the largest and smallest numbers stored in an integer array.

**Important initialization:**

```c
int small = ar[0];
int large = ar[0];
```

**Concepts:** Array indexing, comparison operators, loops and conditional statements.

**Result:** Successfully completed.

## Daily Performance

| Question | Score |
|---|---:|
| Q1 – Read and Display Array Elements | 10/10 |
| Q2 – Sum and Average | 10/10 |
| Q3 – Largest and Smallest | 10/10 |
| **Total** | **30/30** |

**Performance: 100%**

## Learning Notes

- Learned how arrays store multiple integers under one variable name.
- Understood that C array indexing starts at `0`.
- Practised accessing array elements using loops.
- Learned to calculate sum and average.
- Practised finding the largest and smallest elements.
- Improved array-based problem-solving skills.

**Important:** The current programs use arrays of size 100. The input count should be between 1 and 100 to avoid accessing elements outside the array.

## Next Challenge

**Day 9 – C Functions**

Planned topics:

1. Understanding functions.
2. Creating and calling functions.
3. Passing arguments.
4. Returning values.

---

**Commit Message:**

`Complete LeetCode Day 8 – C Integer Arrays`