# Day 13 – Python Sets

**Date:** 23 December 2026  
**Language:** Python  
**Topic:** Sets and Set Operations  
**Score:** 30/30

## 🎯 Objective

Learn how to create sets, remove duplicate elements automatically, and perform mathematical set operations using Python.

## 📝 Problems Solved

### 1. Remove Duplicate Numbers
- Accepted multiple numbers from the user.
- Stored the numbers in a list.
- Converted the list into a set using `set()`.
- Automatically removed duplicate elements.
- Displayed the unique numbers.

### 2. Find Common Elements
- Accepted elements for two separate lists.
- Converted both lists into sets.
- Used the intersection operator `&`.
- Identified and displayed elements common to both sets.

### 3. Set Difference
- Accepted elements for two separate lists.
- Converted both lists into sets.
- Used the difference operator `-`.
- Found elements present in the first set but absent from the second set.

## 📚 Concepts Learned

- Creating sets using `{}`.
- Converting lists into sets using `set()`.
- Removing duplicate elements.
- Adding and removing set elements.
- Set union (`|`).
- Set intersection (`&`).
- Set difference (`-`).
- Understanding directional set difference.
- Using functions with sets.
- Input validation using `try-except`.

## 💡 Key Learning

A Python set stores unique elements and supports mathematical operations such as union, intersection and difference.

Example:

```python
A = {10, 20, 30, 40}
B = {30, 40, 50, 60}

print("Union:", A | B)
print("Intersection:", A & B)
print("Difference:", A - B)
```

**Output:**

```text
Union: {10, 20, 30, 40, 50, 60}
Intersection: {40, 30}
Difference: {10, 20}
```

*Note: Set element display order is not guaranteed.*

## 🏆 Results

| Problem | Score |
|---|---:|
| Remove Duplicate Numbers | 10/10 |
| Find Common Elements | 10/10 |
| Set Difference | 10/10 |
| **Total** | **30/30** |

## ✅ Status

- [x] Question 1 completed
- [x] Question 2 completed
- [x] Question 3 completed
- [x] Day 13 completed

**Final Score: 30/30**

---

*Part of the TechMastery-LeetCode journey (2026–2030).*  
*Learn → Practice → Improve → Build.*