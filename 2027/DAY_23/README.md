# LeetCode Practice – Day 23

## Day Information
- **Day:** 23
- **Language:** C
- **Level:** Beginner
- **Total Questions:** 3
- **Maximum Marks:** 30
- **Final Score:** 30/30
- **Percentage:** 100%
- **Correction Attempts:** 0
- **Status:** Completed

---

## Q1 – Basic Variable Operations

**Marks: 10/10**

### Requirements
1. Declare two integer variables.
2. Accept two numbers using `scanf()`.
3. Calculate their sum.
4. Display both numbers and their sum.
5. Use `int`, `scanf()`, and `printf()`.
6. Do not use arrays or additional functions.

### Submitted Code
```c
#include <stdio.h>
int main()
{
    int a,b;
    int s;
    printf("Enter first number:");
    scanf("%d",&a);
    printf("Enter second number:");
    scanf("%d",&b);
    s=a+b;
    printf("The sum of %d and %d is %d\n",a,b,s);
    return 0;
}
```

### Evaluation
- Correct variable declaration.
- Correct input using `scanf()`.
- Correct use of `&` with `scanf()`.
- Correct addition.
- Correct output formatting.

**Score: 10/10**

---

## Q2 – Positive, Negative or Zero

**Marks: 10/10**

### Requirements
1. Accept an integer from the user.
2. Check whether the number is positive, negative, or zero.
3. Use `if`, `else if`, and `else`.
4. Do not use loops.

### Submitted Code
```c
#include <stdio.h>
int main()
{
    int a;
    printf("Enter a number:");
    scanf("%d",&a);
    if (a<0)
    {
        printf("The number is Negative\n");
    }
    else if (a==0)
    {
        printf("The number is Zero\n");
    }
    else
    {
        printf("The number is Positive\n");
    }
    return 0;
}
```

### Evaluation
- Correct input.
- Correct negative-number condition.
- Correct zero condition.
- Correct positive-number condition.
- Correct use of `if`, `else if`, and `else`.

**Important Concept:**
- `=` means assignment.
- `==` means comparison.

**Score: 10/10**

---

## Q3 – Print Numbers Using a Loop

**Marks: 10/10**

### Requirements
1. Accept an integer `n`.
2. Print numbers from `1` to `n`.
3. Use a `for` loop.
4. Do not use arrays.

### Submitted Code
```c
#include <stdio.h>
int main()
{
    int a;
    printf("Enter a number:");
    scanf("%d",&a);
    for (int i=1;i<=a;i++)
    {
        printf("%d\n",i);
    }
    return 0;
}
```

### Evaluation
- Correct input.
- Correct loop initialization.
- Correct loop condition.
- Correct increment.
- Correct output.

### Understanding the For Loop

```c
for (int i=1; i<=a; i++)
```

- `int i=1` – Initialization.
- `i<=a` – Condition.
- `i++` – Increment.

**Score: 10/10**

---

## Final Results

| Question | Topic | Score |
|---|---|---:|
| Q1 | Basic Variable Operations | 10/10 |
| Q2 | Positive, Negative or Zero | 10/10 |
| Q3 | Printing Numbers Using a Loop | 10/10 |
| **Total** | | **30/30** |

### Performance
- Original Score: 30/30
- Correction Deductions: 0
- Final Score: 30/30
- Percentage: 100%
- Correction Attempts: 0

---

## Concepts Practised

- `#include <stdio.h>`
- `int`
- Variable declaration
- `scanf()`
- `printf()`
- `&` operator in `scanf()`
- Arithmetic addition
- Comparison operators
- `if`, `else if`, `else`
- `for` loop
- Increment operator `++`
- `return 0`

---

## Teacher Feedback

Excellent work!

You successfully completed all three beginner-level C programming questions without any corrections.

You demonstrated a good understanding of:
1. Variables and basic input/output.
2. Arithmetic operations.
3. Conditional statements.
4. Basic `for` loops.

### Learning Status

**Day 23: Successfully Completed – 100%**

The next lessons will gradually strengthen C fundamentals before moving into more advanced programming topics.

---

*End of Day 23 Report.*