# ============================================================
# File: 02_find_max_min.py
# Topic: Find maximum and minimum in an array
# ============================================================

def find_max_min(arr):
    if not arr:                     # edge case: empty array
        return None, None

    max_val = arr[0]
    min_val = arr[0]

    for num in arr:
        if num > max_val:
            max_val = num
        if num < min_val:
            min_val = num

    return max_val, min_val

arr = [12, 45, 2, 67, 34, 9]
max_num, min_num = find_max_min(arr)

print("Maximum:", max_num)
print("Minimum:", min_num)

# -------------------- Practice Exercise --------------------
# Modify the function to also return the second largest number


# ====================== AI PROMPT ======================
# Copy the prompt below and paste it to any AI
# =======================================================
"""
I am a beginner in DSA.
Explain the find_max_min function step by step.

Also cover:
1. Why do we initialize max and min with arr[0]?
2. What happens if the array is empty?
3. How to find second largest element?
4. Time and space complexity of this approach
5. Give 3 variations of this problem
"""

************************************************************************************************************************************************************************************************************
************************************************************************************************************************************************************************************************************
 Topic: Find Maximum and Minimum in an Array (`02_find_max_min.py`)

 1. Explain the `find_max_min()` function step by step.

**Answer:**

The `find_max_min()` function is used to find the largest (maximum) and smallest (minimum) elements in an array.

**Step 1: Define the Function**

```python
def find_max_min(arr):
```
- Defines a function named `find_max_min`.
- It takes an array as an argument.

**Step 2: Check Whether the Array Is Empty**

```python
if not arr:
    return None, None
```
- Checks whether the array contains any elements.
- If the array is empty, it returns `None, None`.

**Step 3: Initialize Maximum and Minimum**

```python
max_val = arr[0]
min_val = arr[0]
```
- Initially, the first element is considered both maximum and minimum.
- These values are updated while traversing the array.

**Step 4: Traverse the Array**

```python
for num in arr:
```
- The loop visits every element in the array one by one.

**Step 5: Find the Maximum Value**

```python
if num > max_val:
    max_val = num
```
- Compares the current element with the maximum value.
- If the current element is greater, it updates the maximum value.

**Step 6: Find the Minimum Value**

```python
if num < min_val:
    min_val = num
```
- Compares the current element with the minimum value.
- If the current element is smaller, it updates the minimum value.

**Step 7: Return the Results**

```python
return max_val, min_val
```
- Returns the largest and smallest elements.

**Example:**

```python
arr = [12, 45, 2, 67, 34, 9]

print(find_max_min(arr))
```

**Output:**
```text
(67, 2)
```

**Explanation:** The maximum element is 67 and the minimum element is 2.
************************************************************************************************************************************************************************************************************
 2. Why do we initialize max and min with `arr[0]`?

We initialize both maximum and minimum values with `arr[0]` because the first element provides a valid starting value for comparison.

Example:

```python
arr = [12, 45, 2, 67, 34]

max_val = arr[0]
min_val = arr[0]
```

Here:
- `max_val = 12`
- `min_val = 12`

Then we compare the remaining elements with these values and update them whenever a larger or smaller element is found.

**Advantages:**
1. It avoids using an arbitrary initial value.
2. It works with both positive and negative numbers.
3. It makes the comparison process simple.
4. It ensures that the initial maximum and minimum are actual array elements.

**Conclusion:** We use `arr[0]` to initialize maximum and minimum because it provides a valid starting point for finding the largest and smallest elements.

************************************************************************************************************************************************************************************************************
3. What happens if the array is empty?

An empty array is an array that contains no elements.

Example:

```python
arr = []
```

If we try to access `arr[0]`, Python raises an `IndexError` because there is no first element.

To avoid this error, we check whether the array is empty before accessing its elements.

**Example:**

```python
def find_max_min(arr):
    if not arr:
        return None, None

    max_val = arr[0]
    min_val = arr[0]

    for num in arr:
        if num > max_val:
            max_val = num

        if num < min_val:
            min_val = num

    return max_val, min_val

print(find_max_min([]))
```

**Output:**
```text
(None, None)
```

**Explanation:**
- `if not arr` checks whether the array is empty.
- If it is empty, the function returns `None, None`.
- This prevents an `IndexError`.

**Conclusion:** Checking for an empty array is important to handle edge cases and avoid runtime errors.
************************************************************************************************************************************************************************************************************
 4. How to find the second largest element?

The second largest element is the second highest distinct value in an array.

We can find it by maintaining two variables:
- `largest` – stores the largest element.
- `second_largest` – stores the second largest distinct element.

**Python Program:**

```python
def find_second_largest(arr):
    largest = None
    second_largest = None

    for num in arr:
        if largest is None or num > largest:
            second_largest = largest
            largest = num

        elif num != largest and (
            second_largest is None or num > second_largest
        ):
            second_largest = num

    return second_largest


arr = [12, 45, 2, 67, 34, 9]

print("Second Largest:", find_second_largest(arr))
```

**Output:**
```text
Second Largest: 45
```

**Explanation:**
1. Traverse the array one element at a time.
2. If the current number is greater than the largest, update both variables.
3. Otherwise, check whether it is smaller than the largest but greater than the second largest.
4. Update the second largest value.
5. Return the second largest distinct element.

If the array contains fewer than two distinct elements, the function returns `None`.

**Time Complexity:** O(n)

**Auxiliary Space Complexity:** O(1)
************************************************************************************************************************************************************************************************************
 5. Give 3 variations of this problem.

Variation 1: Find the Second Smallest Element**

Find the second smallest distinct element in an array.

```python
def find_second_smallest(arr):
    smallest = None
    second_smallest = None

    for num in arr:
        if smallest is None or num < smallest:
            second_smallest = smallest
            smallest = num

        elif num != smallest and (
            second_smallest is None or num < second_smallest
        ):
            second_smallest = num

    return second_smallest


arr = [12, 45, 2, 67, 34, 9]

print("Second Smallest:", find_second_smallest(arr))
```

**Output:**
```text
Second Smallest: 9
```

**Variation 2: Find the Difference Between Maximum and Minimum**

Find the difference between the largest and smallest elements.

```python
arr = [12, 45, 2, 67, 34, 9]

maximum = max(arr)
minimum = min(arr)

difference = maximum - minimum

print("Difference:", difference)
```

**Output:**
```text
Difference: 65
```

**Variation 3: Count the Maximum and Minimum Elements**

Count how many times the maximum and minimum values occur in an array.

```python
arr = [5, 2, 9, 2, 9, 1, 9, 1]

maximum = max(arr)
minimum = min(arr)

print("Maximum:", maximum)
print("Maximum Count:", arr.count(maximum))

print("Minimum:", minimum)
print("Minimum Count:", arr.count(minimum))
```

**Output:**
```text
Maximum: 9
Maximum Count: 3
Minimum: 1
Minimum Count: 2
```

---

## Time and Space Complexity Summary

| Operation | Time Complexity |
|---|---|
| Find Maximum | O(n) |
| Find Minimum | O(n) |
| Find Maximum and Minimum Together | O(n) |
| Find Second Largest | O(n) |
| Find Second Smallest | O(n) |

**Auxiliary Space Complexity:** O(1) for these approaches because they use a constant number of extra variables.
************************************************************************************************************************************************************************************************************
************************************************************************************************************************************************************************************************************



