# COM4043 Computing Skills
## Assessment 1 Portfolio

**Academic year:** 2026/27  
**Selected tasks:** 1, 2, 5, 6 and 7 (mandatory)  
**Student name:** Stephen Clark  
**Student ID:** 2513273  
**Submission date:** 10 December 2026

> **Before submitting:** Check the details above and make sure you can explain the work. The brief asks for a Word document or PDF, so export this file with the diagrams showing. Include the required dated evidence of Copilot use.

---

# Task 1 — Smart Room Lighting System

**Task brief:** Represent the lighting rule with a Boolean expression and logic diagram, complete its truth table, and explain what happens when the room is empty but dark.

### Q1. Boolean expression

Let `P = 1` when a person is present and `D = 1` when the room is dark. The lights switch on only if both conditions are true:

```text
S = P AND D
S = P · D
```

### Q2. Logic diagram

```mermaid
flowchart LR
    P["P: person present"] --> AND{"AND"}
    D["D: room is dark"] --> AND
    AND --> S["S: lights on"]
```

### Q3. Truth table

| P | D | S |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

### Q4. Empty but dark

If the room is empty, `P = 0`. Even when it is dark, `D = 1`, so `S = P AND D = 0 AND 1 = 0`. The lights remain off because the system requires both a person and darkness.

---

# Task 2 — Optimising University Commuting Time and Cost

**Task:** Compare commuting time and cost, choose the most economical option using a mathematical model, and consider how realistic that choice is.

### Step 1: Define the problem

Four ways of travelling to campus five days a week are compared. The comparison includes both the fare and the value of the time spent travelling.

### Step 2: Assumptions

- The student travels to campus and back on each of five days.
- Journey times are one way: walking takes 3 hours, cycling 46 minutes, the bus 1 hour and the train 25 minutes.
- The bus costs £5 per day and the train £4.50 per day, including the return journey. Walking is free. Cycle maintenance is estimated at £1 per day.
- Travel time is valued at £2 per hour.
- This gives ten one-way journeys each week. Actual journey times may vary. The calculation does not include waiting time, ticket discounts, weather, safety, accessibility, reliability or equipment costs.

### Step 3: Build the model

For each mode:

```text
Weekly hours = 2 journeys/day × 5 days × one-way travel time in hours
Weekly direct cost = daily cost × 5
Weekly total cost = weekly direct cost
                    + (£2/hour × weekly hours)
```

### Step 4: Calculate and interpret

| Mode | One-way time | Return travel time/week | Direct cost/week | Time value/week | Total cost/week |
|---|---:|---:|---:|---:|---:|
| Walking | 3 h | 30.00 h | £0.00 | £60.00 | £60.00 |
| Cycling | 46 min | 7.67 h | £5.00 | £15.33 | £20.33 |
| Bus | 1 h | 10.00 h | £25.00 | £20.00 | £45.00 |
| Train | 25 min | 4.17 h | £22.50 | £8.33 | £30.83 |

Cycling has the lowest weekly total at £20.33. The train is quickest, but its higher fare makes its total £30.83. Walking has no fare, but its long journey time gives it the highest time cost. The £1 daily cycle-maintenance cost is an estimate; excluding it would reduce cycling's weekly total by £5.

The graph plots weekly return-journey time on the horizontal axis and weekly total cost on the vertical axis. Each category label gives the mode and its weekly journey time; the height of each bar gives its weekly total cost.

```mermaid
xychart-beta
    title "Weekly commuting time and total cost"
    x-axis "Return travel time (hours/week; mode)" ["4.17 Train", "7.67 Cycle", "10 Bus", "30 Walk"]
    y-axis "Total cost (£ per week, including time)" 0 --> 65
    bar [30.83, 20.33, 45, 60]
```

*Figure 1. Weekly total cost plotted against weekly return-journey time. Each horizontal-axis label shows the mode and travel time. Totals include time valued at £2 per hour.*

### Sensitivity check

The result depends on how much the student values their time. If `v` is the value of an hour in pounds, cycling costs `£5 + (23/3)v` a week, while the train costs `£22.50 + (25/6)v`. They cost the same when `v = £5/hour`. Below that, cycling is cheaper; above that, the train is cheaper. At £2/hour, cycling costs £20.33 per week and the train costs £30.83. The bus is slower and costs more per day than the train, so it is not the least-cost option.

### Step 5: Evaluate the model

The result depends on the figures used. The travel times are treated as one-way journeys, and the bus and train prices as the cost of a return commute. If they mean something different, the calculations and recommendation will change. Actual fares, journey times, cycle routes and personal circumstances could also affect the choice. The model leaves out waiting and reliability, and treats travel time as if it were the same every day. A more detailed model could use exact fares, recorded door-to-door journey times and these other factors. The graph compares the four travel options.

---

# Task 5 — Exploring Data Structure Through Real-World Applications

**Task:** Show how data structures could represent a university's courses and campus paths, discuss the support-desk queue, and demonstrate undo and redo with Python.

### Q1. Academic structure

A nested dictionary represents faculties, their departments and the courses offered by each department:

```python
university = {
    "Faculty of Computing": {
        "Computer Science": [
            "BSc Computer Science",
            "MSc Computing",
        ],
        "Digital Technologies": [
            "BSc Cyber Security",
            "BSc Data Science",
        ],
    },
    "Faculty of Business": {
        "Management": ["BA Business Management"],
        "Accounting": ["BSc Accounting and Finance"],
    },
}
```

The structure is faculty → department → courses. Dictionaries associate each name with its departments or courses, while lists hold several items at the same level.

### Q2. Campus buildings as a graph

Represent each building as a vertex and each direct pathway as an undirected edge. This graph includes seven campus buildings and their pathways:

```mermaid
graph LR
    Library --- Faculty
    Library --- StudentCentre["Student Centre"]
    Faculty --- ITServices["IT Services"]
    Faculty --- DataCentre["Data Centre"]
    StudentCentre --- Residence
    ITServices --- DataCentre
    Residence --- SportsHall["Sports Hall"]
    DataCentre --- SportsHall
```

For example, a route from the Library to the Sports Hall can use Library → Faculty → Data Centre → Sports Hall. Each line is a direct, bidirectional pathway.

The same graph as an adjacency list:

```python
campus = {
    "Library": ["Faculty", "Student Centre"],
    "Faculty": ["Library", "IT Services", "Data Centre"],
    "Student Centre": ["Library", "Residence"],
    "IT Services": ["Faculty", "Data Centre"],
    "Data Centre": ["Faculty", "IT Services", "Sports Hall"],
    "Residence": ["Student Centre", "Sports Hall"],
    "Sports Hall": ["Data Centre", "Residence"],
}
```

### Q3. IT support waiting order

The usual arrival-order system is a queue: first in, first out (FIFO). Helping the latest arrival first would work like a stack: last in, first out (LIFO). That could leave someone who arrived earlier waiting while newer students are helped, and in busy periods they might keep being passed over. FIFO is fairer for a general support desk. Urgent cases could be handled with a separate priority rule.

### Q4. Undo and redo

The application can keep an undo stack and a redo stack. Undo moves the latest action from the undo stack to the redo stack; redo moves it back. If the student makes a new edit after undoing something, the redo history should be cleared.

Starting actions:

1. Insert a title
2. Add a paragraph
3. Insert an image
4. Add a table

Three undo operations reverse, in order: **Add a table; Insert an image; Add a paragraph.** The document then contains only the title.

```python
actions = [
    "Insert a title",
    "Add a paragraph",
    "Insert an image",
    "Add a table",
]
undo_stack = actions.copy()
redo_stack = []

undone = []
for _ in range(3):
    action = undo_stack.pop()
    redo_stack.append(action)
    undone.append(action)

print("Undo order:", undone)

restored = []
for _ in range(2):
    action = redo_stack.pop()
    undo_stack.append(action)
    restored.append(action)

print("Redo order:", restored)
print("Current actions:", undo_stack)
```

Expected output:

```text
Undo order: ['Add a table', 'Insert an image', 'Add a paragraph']
Redo order: ['Add a paragraph', 'Insert an image']
Current actions: ['Insert a title', 'Add a paragraph', 'Insert an image']
```

---

# Task 6 — Sorting and Searching Algorithms

**Task:** Sort the supplied records by score, find student `102640802` using linear and binary search, and compare the methods.

### Q1. Selection sort by assessment score

Selection sort looks for the lowest score still unsorted and swaps it into the next position. Repeating this sorts the whole list.

```python
students = [
    {"id": 102640804, "name": "Alice", "score": 74},
    {"id": 102640807, "name": "Ben", "score": 65},
    {"id": 102640806, "name": "Charls", "score": 87},
    {"id": 102640802, "name": "David", "score": 58},
    {"id": 102640803, "name": "Emma", "score": 71},
    {"id": 102640805, "name": "Frank", "score": 92},
    {"id": 102640809, "name": "Grace", "score": 66},
    {"id": 102640801, "name": "Henry", "score": 68},
    {"id": 102640808, "name": "Ian", "score": 83},
    {"id": 102640807, "name": "Jack", "score": 67},
]


def selection_sort(records, key):
    result = [record.copy() for record in records]
    for first in range(len(result) - 1):
        smallest = first
        for current in range(first + 1, len(result)):
            if result[current][key] < result[smallest][key]:
                smallest = current
        result[first], result[smallest] = (
            result[smallest],
            result[first],
        )
    return result


by_score = selection_sort(students, "score")
for student in by_score:
    print(student["id"], student["name"], student["score"])
```

Sorted records (ascending):

| Student ID | Name | Score |
|---:|---|---:|
| 102640802 | David | 58 |
| 102640807 | Ben | 65 |
| 102640809 | Grace | 66 |
| 102640807 | Jack | 67 |
| 102640801 | Henry | 68 |
| 102640803 | Emma | 71 |
| 102640804 | Alice | 74 |
| 102640808 | Ian | 83 |
| 102640806 | Charls | 87 |
| 102640805 | Frank | 92 |

### Q2. Practical use

Staff could sort scores to prepare a merit list or see who may need extra support. Only authorised staff should have access to student records.

### Q3. Linear search for student ID 102640802

```python
def linear_search(records, student_id):
    for record in records:
        if record["id"] == student_id:
            return record
    return None


print(linear_search(students, 102640802))
```

**Result:** David, ID 102640802, score 58. In the supplied order, this requires four comparisons.

### Q4. Binary search for student ID 102640802

Binary search only works if the records are sorted by the value being searched. The records are sorted by ID first, then the target is compared with the middle ID:

```python
def binary_search(records, student_id):
    low = 0
    high = len(records) - 1
    while low <= high:
        middle = (low + high) // 2
        candidate = records[middle]
        if candidate["id"] == student_id:
            return candidate
        if candidate["id"] < student_id:
            low = middle + 1
        else:
            high = middle - 1
    return None


by_id = sorted(students, key=lambda record: record["id"])
print(binary_search(by_id, 102640802))
```

**Result:** David, ID 102640802, score 58. With the given input order sorted by ID, binary search checks ID 102640805 first and ID 102640802 second: two comparisons.

### Q5. Comparison

For this one lookup, linear search is the more straightforward choice: it finds David in four comparisons without first sorting the list. Binary search takes two comparisons once the records are sorted, but sorting also takes time. If the records are already sorted, or there are many searches to make, binary search is faster as the list grows: O(log n) comparisons instead of O(n). ID 102640807 appears twice, for Ben and Jack, even though the question says every ID is unique. That record needs checking, although it does not affect the search for David.

---

# Task 7 — Reflection on Learning, Technical Challenges and Skills

I have mainly used Python and Visual Studio Code this semester. Some of the material covered things I already knew, so at times I found it hard to stay engaged. I need to do more to extend my learning when class material feels like revision. I can still use familiar topics to check whether I can explain and apply them. For instance, the lighting task asks for the same rule to be shown as an expression, diagram and truth table. These are different ways to represent one problem, and checking that they agree is a practical way to test understanding. The sorting and searching task also makes the difference between searching an unsorted list and sorting first visible.

Before the year started, I changed operating systems and lost access to the remote-desktop service I had used at university. I was also concerned that the old service was no longer secure enough. My partner helped me set up a different service that they host, and it now works reliably for me. I learned that changing one part of a setup, such as the operating system, can affect other services. Asking someone with more experience for help was useful when I could not resolve the problem myself. In future, I would check compatibility and security before changing a system I rely on.

I also had a Wi-Fi problem on my Pixel phone after an update. I took it to the university IT desk, but they could not find the cause during that visit. The cause was later identified through information found online. I think a later update may fix the problem, but I have not checked this yet, so I cannot say that it is resolved. This reminded me to separate what I know from what I only suspect. If I investigate it again, I would record the phone model, software version and steps that reproduce the problem, then test the suggested update and check whether Wi-Fi works afterwards. That would give me better evidence than assuming the update fixed it.

I want to get better at learning independently, especially when the course material is familiar. Next semester, I plan to learn Rust. I will start with the basics, practise with small programs and choose a simple project to work on. I also want to get into the habit of writing down what went wrong when I debug something and what showed me that the fix worked. When I get stuck, I will use documentation and examples to understand the issue, then try the solution myself rather than just copying it. This should help me make better use of my Python experience and give me a new challenge. I have not decided exactly what the project will be yet, so choosing and finishing a small one will be a useful first goal. More generally, I want to be more active in finding work that stretches what I already know.

---

# References and Declaration

### Generative AI declaration

GitHub Copilot in Visual Studio Code was used to help plan and draft parts of this portfolio, including explanations and code examples. The work should be checked and understood before submission, and dated evidence of this use should be included as required by the assessment brief.

### Reference

GitHub. (n.d.). *GitHub Copilot* [Generative AI coding assistant]. https://github.com/features/copilot
