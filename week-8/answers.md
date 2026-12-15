# COM4043 Week 8 Lab 1 Answers

## Part I — Lecture Review Quiz

1. **How does a computer solve problems?**  
   It analyses and specifies the problem, develops and tests an algorithm,
   implements the algorithm as code, tests the program, and then maintains it
   as requirements change.
2. **What is an algorithm?**  
   An algorithm is a finite, ordered set of instructions that solves a problem
   using a finite amount of data and time.
3. **What is a linear search?**  
   It checks each item in sequence until the target is found or the list ends.
   For example, it can find a name in an unsorted class list.
4. **What is a binary search?**  
   It repeatedly checks the middle item of a sorted list and discards the half
   that cannot contain the target. For example, it can find a word in a sorted
   dictionary.
5. **What is selection sort?**  
   It repeatedly finds the smallest item in the unsorted section and swaps it
   into the next sorted position. It can sort products by price.
6. **What is bubble sort?**  
   It repeatedly compares adjacent items and swaps them when they are in the
   wrong order. It is simple but inefficient for large lists.
7. **What is insertion sort?**  
   It takes each next item and inserts it into its correct position in the
   already sorted section, like arranging playing cards.

## Part II — Algorithms

The complete Python implementation is in [main.py](main.py).

### Task 1: Linear Search versus Binary Search

The target is `Peter`.

- Linear search finds `Peter` at index `22` after **23 comparisons**.
- Binary search checks:

| Step | Search range | Middle index | Middle value | Decision |
| ---: | --- | ---: | --- | --- |
| 1 | 0–25 | 12 | Henry | Search right |
| 2 | 13–25 | 19 | Mannus | Search right |
| 3 | 20–25 | 22 | Peter | Found |

Binary search is more efficient for this sorted list: it uses 3 comparisons
instead of 23. Linear search is still useful when data is unsorted or when
sorting the data first would not be worthwhile.

### Task 2: Selection Sort

Initial list:

`[11, 41, 2, 68, 23, 54, 26, 72, 8, 91, 15, 37]`

| Pass | List after selecting the next minimum |
| ---: | --- |
| 1 | `[2, 41, 11, 68, 23, 54, 26, 72, 8, 91, 15, 37]` |
| 2 | `[2, 8, 11, 68, 23, 54, 26, 72, 41, 91, 15, 37]` |
| 3 | `[2, 8, 11, 68, 23, 54, 26, 72, 41, 91, 15, 37]` |
| 4 | `[2, 8, 11, 15, 23, 54, 26, 72, 41, 91, 68, 37]` |
| 5 | `[2, 8, 11, 15, 23, 26, 54, 72, 41, 91, 68, 37]` |
| 6 | `[2, 8, 11, 15, 23, 26, 37, 72, 41, 91, 68, 54]` |
| 7 | `[2, 8, 11, 15, 23, 26, 37, 41, 72, 91, 68, 54]` |
| 8 | `[2, 8, 11, 15, 23, 26, 37, 41, 54, 91, 68, 72]` |
| 9 | `[2, 8, 11, 15, 23, 26, 37, 41, 54, 68, 91, 72]` |
| 10 | `[2, 8, 11, 15, 23, 26, 37, 41, 54, 68, 72, 91]` |
| 11 | `[2, 8, 11, 15, 23, 26, 37, 41, 54, 68, 72, 91]` |

Sorted result:

`[2, 8, 11, 15, 23, 26, 37, 41, 54, 68, 72, 91]`

### Task 3: Bubble Sort

Initial list:

`[9, 8, 5, 3, 11, 7]`

| Pass | List after the pass |
| ---: | --- |
| 1 | `[8, 5, 3, 9, 7, 11]` |
| 2 | `[5, 3, 8, 7, 9, 11]` |
| 3 | `[3, 5, 7, 8, 9, 11]` |
| 4 | `[3, 5, 7, 8, 9, 11]` |

Sorted result:

`[3, 5, 7, 8, 9, 11]`

### Task 4: Insertion Sort

The Task 2 list is sorted as follows:

| Pass | List after inserting the next value |
| ---: | --- |
| 1 | `[11, 41, 2, 68, 23, 54, 26, 72, 8, 91, 15, 37]` |
| 2 | `[2, 11, 41, 68, 23, 54, 26, 72, 8, 91, 15, 37]` |
| 3 | `[2, 11, 41, 68, 23, 54, 26, 72, 8, 91, 15, 37]` |
| 4 | `[2, 11, 23, 41, 68, 54, 26, 72, 8, 91, 15, 37]` |
| 5 | `[2, 11, 23, 41, 54, 68, 26, 72, 8, 91, 15, 37]` |
| 6 | `[2, 11, 23, 26, 41, 54, 68, 72, 8, 91, 15, 37]` |
| 7 | `[2, 11, 23, 26, 41, 54, 68, 72, 8, 91, 15, 37]` |
| 8 | `[2, 8, 11, 23, 26, 41, 54, 68, 72, 91, 15, 37]` |
| 9 | `[2, 8, 11, 23, 26, 41, 54, 68, 72, 91, 15, 37]` |
| 10 | `[2, 8, 11, 15, 23, 26, 37, 41, 54, 68, 72, 91]` |
| 11 | `[2, 8, 11, 15, 23, 26, 37, 41, 54, 68, 72, 91]` |

### Task 5: Comparison

| Algorithm | Core idea | Advantages | Disadvantages |
| --- | --- | --- | --- |
| Selection sort | Select the minimum and place it next. | Simple, predictable, few swaps. | \(O(n^2)\), slow for large lists, not stable by default. |
| Bubble sort | Swap adjacent out-of-order values repeatedly. | Very simple; can stop early if already sorted. | \(O(n^2)\) average/worst case; many swaps. |
| Insertion sort | Insert each value into the sorted prefix. | Fast for small or nearly sorted lists; stable and in-place. | \(O(n^2)\) average/worst case. |
