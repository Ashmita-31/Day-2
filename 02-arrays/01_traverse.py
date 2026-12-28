# ============================================================
# File: 01_traverse.py
# Topic: How to traverse (go through) an array
# ============================================================

arr = [5, 2, 9, 1, 7]

# Method 1 - using index
for i in range(len(arr)):
    print("Index:", i, "Value:", arr[i])

print("-")

# Method 2 - direct values
for value in arr:
    print(value)

# -------------------- Practice Exercise --------------------
# Print only the even numbers from the array


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am learning DSA with Python.
Explain how array traversal works using the code in 01_traverse.py.

Also explain:
1. Difference between for i in range(len(arr)) and for value in arr
2. When should I use index and when should I use direct value?
3. Give 3 practice problems on array traversal
4. Time complexity of traversing an array
"""

******************************************************************************************************************************************************************************************************************
******************************************************************************************************************************************************************************************************************
  Topic: Array Traversal (`01_traverse.py`)
  
 1. Explain how array traversal works using the code in `01_traverse.py`.

Array traversal is the process of accessing each element of an array one by one.

In Python, we can traverse an array using two methods.

**Method 1: Using Index**

```python
arr = [5, 2, 9, 1, 7]

for i in range(len(arr)):
    print("Index:", i, "Value:", arr[i])
```

**Output:**
```text
Index: 0 Value: 5
Index: 1 Value: 2
Index: 2 Value: 9
Index: 3 Value: 1
Index: 4 Value: 7
```

**Explanation:**
- `len(arr)` returns the total number of elements.
- `range()` generates index positions from 0 to 4.
- `arr[i]` accesses the element at the specified index.
- The loop visits every element one by one.

**Method 2: Using Direct Values**

```python
arr = [5, 2, 9, 1, 7]

for value in arr:
    print(value)
```

**Output:**
```text
5
2
9
1
7
```

In this method, the loop directly accesses each element without using its index.
******************************************************************************************************************************************************************************************************************
2. Difference between `for i in range(len(arr))` and `for value in arr`.

Both methods are used to traverse an array, but they access elements differently.

| Index-Based Traversal | Direct Value Traversal |
|---|---|
| Uses index positions. | Uses direct values. |
| Accesses elements using `arr[i]`. | Accesses elements directly. |
| Index is available. | Index is not directly available. |
| Useful when position is required. | Useful when only values are required. |

**Example:**

```python
arr = [10, 20, 30]

# Index-based traversal
for i in range(len(arr)):
    print(i, arr[i])

# Direct value traversal
for value in arr:
    print(value)
```
******************************************************************************************************************************************************************************************************************
 3. When should I use index and when should I use direct value?

**Use Index-Based Traversal When:**
1. When we need the position of an element.
2. When we want to update an element.
3. When we need to compare elements using their positions.
4. When we need to access previous or next elements.

**Example:**

```python
arr = [10, 20, 30]

for i in range(len(arr)):
    print("Index:", i, "Value:", arr[i])
```

**Use Direct Value Traversal When:**
1. When we only need to print elements.
2. When we want to calculate the sum.
3. When we want to find even or odd numbers.
4. When we need to process each element directly.

**Example:**

```python
arr = [10, 20, 30]

for value in arr:
    print(value)
```

**Conclusion:** Use index-based traversal when the position matters. Use direct value traversal when only the element matters.
******************************************************************************************************************************************************************************************************************
4. Give 3 practice problems on array traversal.

**Problem 1: Print only even numbers from an array.**

```python
arr = [5, 2, 9, 4, 7, 8]

for value in arr:
    if value % 2 == 0:
        print(value)
```

**Output:**
```text
2
4
8
```

**Problem 2: Find the sum of all elements in an array.**

```python
arr = [10, 20, 30, 40, 50]

total = 0

for value in arr:
    total += value

print("Sum:", total)
```

**Output:**
```text
Sum: 150
```

**Problem 3: Find the largest element in an array.**

```python
arr = [12, 45, 23, 67, 34]

largest = arr[0]

for value in arr:
    if value > largest:
        largest = value

print("Largest element:", largest)
```

**Output:**
```text
Largest element: 67
```
******************************************************************************************************************************************************************************************************************
 5. What is the time complexity of traversing an array?

The time complexity of array traversal is **O(n)**, where `n` represents the total number of elements in the array.

**Explanation:**
- Each element is visited exactly once.
- If the array contains 5 elements, the loop executes 5 times.
- If the array contains 100 elements, the loop executes 100 times.
- Therefore, execution time increases proportionally with the number of elements.

**Time Complexity:** O(n)

**Auxiliary Space Complexity:** O(1), because only a constant amount of extra space is used during traversal.

**Conclusion:** Array traversal takes linear time because every element must be visited once.

******************************************************************************************************************************************************************************************************************
******************************************************************************************************************************************************************************************************************



 
