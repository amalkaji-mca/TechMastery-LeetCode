# Day 18 – Python Bubble Sort

**Date:** 28 December 2026  
**Language:** Python  
**Topic:** Bubble Sort  
**Final Score:** 30/30  
**Percentage:** 100%

## Daily Results

| Question | Topic | Score |
|---|---|---:|
| Q1 | Bubble Sort – Ascending Order | 10/10 |
| Q2 | Bubble Sort – Descending Order | 10/10 |
| Q3 | Bubble Sort – Display Every Pass | 10/10 |
| **Total** | | **30/30** |

---

## Question 1 – Bubble Sort Ascending Order

**Score: 10/10**

### Requirements
1. Accept the number of elements.
2. Accept integer elements.
3. Use Bubble Sort.
4. Compare adjacent elements.
5. Swap when the left element is greater.
6. Do not use `sort()` or `sorted()`.
7. Display the original and sorted lists.

### Submitted Code

```python
def sort(lst):
    n = len(lst)

    for i in range(n):
        for j in range(0, n-i-1):
            if lst[j] > lst[j+1]:
                lst[j], lst[j+1] = lst[j+1], lst[j]

    print("Sorted List:", lst)


if __name__ == "__main__":
    while 1:
        try:
            n = int(input("Enter no. of elements needed in the list:"))
            break
        except ValueError:
            print("The limit must be integer")
            continue

    lst = []

    for i in range(n):
        while 1:
            try:
                num = int(input("Enter the element:"))
                break
            except ValueError:
                print("The limit must be integer")
                continue

        lst.append(num)

    print("Original list:", lst)
    sort(lst)
```

### Evaluation
- Correct Bubble Sort implementation.
- Correct adjacent-element comparison.
- Correct swapping.
- Correct shrinking inner-loop range.
- Correct input validation.
- Correct output.

**Final Score: 10/10**

---

## Question 2 – Bubble Sort Descending Order

**Score: 10/10**

### Requirements
1. Accept the number of elements.
2. Accept integer elements.
3. Use nested loops.
4. Compare adjacent elements.
5. Swap when the left element is smaller.
6. Do not use `sort()` or `sorted()`.
7. Display original and sorted lists.

### Important Code

```python
def sort(lst):
    n = len(lst)

    for i in range(n):
        for j in range(0, n-i-1):
            if lst[j] < lst[j+1]:
                lst[j], lst[j+1] = lst[j+1], lst[j]

    print("Sorted List:", lst)
```

### Evaluation
- Correct descending-order comparison.
- Correct adjacent-element swapping.
- Correct nested loops.
- Correct input handling.
- Correct output.

### Important Learning

The main difference between ascending and descending Bubble Sort is the comparison condition.

Ascending:

```python
if lst[j] > lst[j+1]:
```

Descending:

```python
if lst[j] < lst[j+1]:
```

**Final Score: 10/10**

---

## Question 3 – Bubble Sort with Pass Display

**Score: 10/10**

### Requirements
1. Accept a list of integers.
2. Use Bubble Sort.
3. Display the list after every complete outer-loop pass.
4. Display the final sorted list.
5. Do not use `sort()` or `sorted()`.
6. Use nested loops.

### Submitted Code

```python
def sort(lst):
    n = len(lst)
    pass_display = 1

    for i in range(n):
        for j in range(0, n-i-1):
            if lst[j] > lst[j+1]:
                lst[j], lst[j+1] = lst[j+1], lst[j]

        print(f"Pass {pass_display}: {lst}")
        pass_display += 1

    print("Sorted List:", lst)


if __name__ == "__main__":
    while 1:
        try:
            n = int(input("Enter no. of elements needed in the list:"))
            break
        except ValueError:
            print("The limit must be integer")
            continue

    lst = []

    for i in range(n):
        while 1:
            try:
                num = int(input("Enter the element:"))
                break
            except ValueError:
                print("The limit must be integer")
                continue

        lst.append(num)

    print("Original list:", lst)
    sort(lst)
```

### Example

Input:

```python
[5, 3, 8, 2]
```

Expected output:

```text
Pass 1: [3, 5, 2, 8]
Pass 2: [3, 2, 5, 8]
Pass 3: [2, 3, 5, 8]
Pass 4: [2, 3, 5, 8]

Sorted List: [2, 3, 5, 8]
```

### Evaluation
- Correct Bubble Sort implementation.
- Correct pass counter.
- Displays the list after each complete pass.
- Displays final sorted list.
- No built-in sorting functions.

**Final Score: 10/10**

---

## Day 18 – Concepts Practised

- Sorting in ascending order.
- Sorting in descending order.
- Bubble Sort algorithm.
- Comparing adjacent elements.
- Swapping list elements.
- Nested loops.
- Outer-loop passes.
- Input validation using `try/except`.
- Displaying intermediate results.

## Final Assessment

| Question | Score |
|---|---:|
| Q1 | 10/10 |
| Q2 | 10/10 |
| Q3 | 10/10 |
| **Final** | **30/30** |

**Percentage: 100%**

### Learning Achievement

Successfully implemented Bubble Sort in ascending and descending order and displayed the list after every pass.

All three questions were completed without correction attempts or deductions.

---

## Git Commands

```powershell
git add .
git commit -m "Complete LeetCode Day 18 – Python Bubble Sort"
git push
```