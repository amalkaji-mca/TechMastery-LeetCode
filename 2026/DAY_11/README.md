# Day 11 – Python Lists

**Date:** 22 December 2026  
**Language:** Python  
**Topic:** Lists and List Operations  
**Score:** 30/30

## 🎯 Objective

Learn how to create lists, store multiple values, access elements, and perform operations using loops and functions.

## 📝 Problems Solved

### 1. Sum of All Elements in a List
- Created a list using user input.
- Used `append()` to add elements.
- Created a function called `read(lst)`.
- Used a `for` loop to visit every element.
- Calculated the total without using the built-in `sum()` function.
- Returned the result using `return`.

### 2. Find the Largest Element in a List
- Accepted multiple numbers from the user.
- Stored the numbers in a list.
- Assumed the first element was the largest.
- Compared every element using a `for` loop.
- Updated the largest value whenever a greater number was found.
- Avoided using the built-in `max()` function.

### 3. Count Even and Odd Numbers
- Created a function called `read(lst)`.
- Used two counters for even and odd numbers.
- Used the modulo operator `%` to identify even and odd numbers.
- Counted both types using a `for` loop.

## 📚 Concepts Learned

- Creating lists.
- List indexing.
- Adding elements using `append()`.
- Accessing list elements.
- Traversing lists using `for` loops.
- Functions with list parameters.
- Returning values from functions.
- Finding the sum of list elements.
- Finding the largest element.
- Counting even and odd numbers.
- Input validation using `try-except`.

## 🏆 Results

| Problem | Score |
|---|---:|
| Sum of List Elements | 10/10 |
| Largest Element | 10/10 |
| Count Even and Odd | 10/10 |
| **Total** | **30/30** |

## 💡 Key Learning

A Python list allows us to store multiple values in a single variable. We can use loops to access and process each element.

Example:

```python
numbers = [10, 20, 30, 40]

for i in numbers:
    print(i)
```

**Output:**
```text
10
20
30
40
```

## ✅ Status

- [x] Question 1 completed
- [x] Question 2 completed
- [x] Question 3 completed
- [x] Day 11 completed

**Final Score: 30/30**

---

*Part of the TechMastery-LeetCode journey (2026–2030).*  
*Learn → Practice → Improve → Build.*