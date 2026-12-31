# Day 20 – Python Searching Algorithms

**Date:** 30 December 2026  
**Status:** Completed (2 questions attempted; Question 3 skipped)  
**Topics:** Linear Search, Binary Search, first and last occurrence

---

## Day Summary

Day 20 continued the study of searching algorithms. Two questions were attempted and evaluated. Question 3 was not attempted because the learner was tired, so the day was closed after Question 2.

| Question | Topic | Final Score |
|---|---|---:|
| Q1 | Linear Search – Find All Occurrences | 10/10 |
| Q2 | Binary Search – First and Last Occurrence | 9/10 |
| Q3 | Linear Search vs Binary Search – Performance Comparison | Not attempted |
| **Total** | **2 questions attempted** | **19/20** |

**Overall result:** 19/20 (95%) across the two attempted questions.

---

## Q1 – Linear Search: Find All Occurrences

**Score: 10/10**

### Requirements

1. Ask for the number of elements.
2. Accept all elements as integers.
3. Ask for a target number.
4. Use Linear Search to find all occurrences.
5. Display every matching index.
6. Display the total number of occurrences.
7. If the target is absent, display `Element not found`.
8. Handle invalid integer inputs using `try-except`.
9. Do not use built-in searching methods such as `index()` or `count()`.

### Evaluation

All stated requirements were satisfied.

- Used a loop to check every list element.
- Displayed every matching index.
- Counted the total occurrences manually.
- Handled invalid integer inputs with `try-except`.
- Did not use built-in searching methods.

**Correction attempts:** 0  
**Final score:** 10/10

---

## Q2 – Binary Search: First and Last Occurrence

**Original score: 8/10**  
**Correction attempts:** 1  
**Correction penalty:** 1 mark  
**Final score: 9/10**

### Requirements

1. Accept the number of elements.
2. Accept integer elements in ascending order without sorting.
3. Accept a target integer.
4. Implement Binary Search manually.
5. Find the first occurrence of the target.
6. Find the last occurrence of the target.
7. Display both indices.
8. If the target is absent, display `Element not found`.
9. Handle invalid integer inputs using `try-except`.

### What was done correctly

- Implemented a separate Binary Search function for the first occurrence.
- Implemented a separate Binary Search function for the last occurrence.
- Used `high = mid - 1` after finding a match to continue searching left for the first occurrence.
- Used `low = mid + 1` after finding a match to continue searching right for the last occurrence.
- Checked that entered list elements were in ascending order.
- Handled invalid integer inputs using `try-except`.
- Tested with the list `[1, 2, 3, 4, 5, 5]` and target `5`; the program displayed first index `4` and last index `5`.

### Correction record

**Initial issue:** The `last_occurance()` function used `n` without defining it inside that function. The first submitted version happened to work in the learner's test because `n` was available as a global variable. However, relying on that global variable made the function less independent.

**Correction made:**

```python
def last_occurance(lst, target):
    n = len(lst)
    low = 0
    high = n - 1
```

This makes the function calculate the list length itself.

**Output condition discussion:** The learner explained that if only the last occurrence were found, it would also be the first occurrence. For a correctly implemented pair of first/last Binary Searches, a present target produces both indices; if it occurs once, the two indices are equal. The output condition can be simplified to check `f == -1` and otherwise display both indices.

**Correction attempts used:** 1/3  
**Penalty:** 1 mark  
**Final score:** 9/10

---

## Q3 – Not Attempted

**Topic:** Linear Search vs Binary Search – Performance Comparison

The question was assigned but not attempted. The learner chose to finish the day after two questions because they were tired.

**Score:** Not graded  
**Status:** Skipped; no marks deducted.

---

## Day 20 Final Result

| Item | Result |
|---|---:|
| Questions attempted | 2 |
| Questions completed | 2 |
| Questions skipped | 1 |
| Marks earned | 19 |
| Marks available for attempted questions | 20 |
| Percentage for attempted questions | 95% |

**Day 20 status: Completed.**

### Key Learning

- Linear Search checks elements one by one.
- Binary Search works on a sorted list.
- To find the first occurrence, continue searching the left half after finding a match.
- To find the last occurrence, continue searching the right half after finding a match.
- A function should calculate or receive the values it needs instead of depending unnecessarily on global variables.

---

**End of Day 20**
