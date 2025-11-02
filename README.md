#  Problem 6 — Count Even and Odd Numbers in an Array

---

##  Problem Statement
Write a Python function to count the total number of **even** and **odd** elements in a given array (list).  

If the array is empty, return `(0, 0)`.

---

##  Approach
1. Initialize two counters: `e_count` for even numbers, `o_count` for odd numbers.
2. Traverse each element in the array:
   - If `num % 2 == 0`, increment `e_count`.
   - Else, increment `o_count`.
3. Return both counters as a tuple `(e_count, o_count)`.

---

##  Time & Space Complexity
- **Time Complexity:** O(n)  
  (Each element is visited once)  
- **Space Complexity:** O(1)  
  (Only two extra counters used)

---

##  Code
```python
def count_even_and_odd_numbers(array):
    if len(array) == 0:
        return 0, 0

    e_count = 0
    o_count = 0
    for num in array:
        if num % 2 == 0:
            e_count += 1
        else:
            o_count += 1
    return e_count, o_count

# Example Usage
array_data1 = [1, 2, 3, 4, 5, 6]
even_arr, odd_arr = count_even_and_odd_numbers(array_data1)
print(f"Even count {even_arr} and Odd count {odd_arr}")
```

---

## Test Cases

| Input | Output |
|--------|--------|
| `[3, 5, 7, 2]` | `Even: 3, Odd: 3` |
| `[]` | `Even: 0, Odd: 0` |
| `[-1, -2, -3, -4, -5, -6]` | `Even: 3, Odd: 3` |
| `[-1, 2, -3, -4, 5, 6]` | `Even: 3, Odd: 3` |
| `[0, 0, 0, 0]` | `Even: 4, Odd: 0` |
| `[0, -1, 2, 3, 0, -4, 6]` | `Even: 4, Odd: 2` |
| `[2, 2, 2, 2, 2, 2]` | `Even: 6, Odd: 0` |
| `[3, 3, 3, 3, 3, 3]` | `Even: 0, Odd: 6` |

---
## Output Example
```
Case1: Even count 3 and Odd count 3
Case2: Even count 0 and Odd count 0
Case3: Even count 3 and Odd count 3
Case4: Even count 3 and Odd count 3
Case5: Even count 4 and Odd count 0
Case6: Even count 4 and Odd count 2
Case7: Even count 6 and Odd count 0
Case8: Even count 0 and Odd count 6
```