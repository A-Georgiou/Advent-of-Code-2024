# 🎄 Advent of Code 2024 - Code Review

## Executive Summary

Your Advent of Code 2024 solutions demonstrate solid problem-solving skills and Python proficiency! You've completed **20 days** with clean, readable code. Below is a detailed review covering code quality, performance, and areas for improvement.

---

## 🌟 Strengths

### 1. **Well-Organized Project Structure**
- Clear separation of each day into its own folder
- Consistent naming convention (`part1.py`, `part2.py`, `input.txt`)
- Reusable `Parser` utility class for input handling

### 2. **Clean, Readable Code**
- Good use of meaningful variable names (`left_list`, `right_list`, `guard_row`, etc.)
- Consistent coding style across solutions
- Functions are well-named and do one thing (`is_minor_increase`, `bfs`, `topological_sort`)

### 3. **Appropriate Algorithm Choices**
- **Day 5 Part 2**: Excellent use of topological sort for ordering dependencies
- **Day 10 Part 2**: Smart use of dynamic programming with memoization
- **Day 13 Part 2**: Elegant use of linear algebra (determinant-based solution) instead of brute force
- **Day 16 Part 2**: Proper implementation of Dijkstra's algorithm with path tracking
- **Day 17**: Clean implementation of a virtual machine emulator

### 4. **Good Use of Python Standard Library**
- `collections.Counter`, `defaultdict`, `deque` used appropriately
- Regular expressions for pattern matching (Day 3)
- `heapq` for priority queue operations (Day 16)

---

## 🐛 Bugs Found

### Critical: Day 11 Part 2 - NameError
**File**: `day-11/part2.py`, Line 31
```python
# Bug: Function is named 'simulate_blink' but called as 'blink'
for i in range(75):
    blink(stone_map)  # ❌ Should be: simulate_blink(stone_map)
```
**Fix**: Change `blink(stone_map)` to `simulate_blink(stone_map)`

### Critical: Day 20 Part 2 - Undefined Variable
**File**: `day-20/part2.py`, Line 110
```python
# Bug: 'min_time_saved' is never defined
if time_saved >= min_time_saved:  # ❌ Variable not defined
```
**Fix**: Add `min_time_saved = 100` before line 109

---

## 🚀 Performance Analysis

### Very Efficient Solutions ✅
| Day | Solution | Time Complexity | Notes |
|-----|----------|-----------------|-------|
| Day 1 | Sorting + Linear scan | O(n log n) | Optimal |
| Day 5 | Topological Sort | O(V + E) | Optimal for DAG ordering |
| Day 10 Part 2 | DP with memoization | O(n × m) | Excellent approach |
| Day 11 Part 2 | HashMap counting | O(n × iterations) | Great optimization over Part 1 |
| Day 13 Part 2 | Cramer's Rule | O(1) per machine | Brilliant math solution |
| Day 19 | Dynamic Programming | O(n × m) | Efficient string matching |

### Could Be Optimized ⚠️

#### Day 6 Part 2 - Brute Force Loop Detection
```python
# Current approach: O(n²) - checks every position for loops
for (row, col) in visited_list:
    # ... places obstacle, runs full simulation
```
**Suggestion**: Consider cycle detection with Brent's or Floyd's algorithm for faster loop detection.

#### Day 7 - BFS Without Pruning
```python
def bfs(result, numbers):
    queue = deque([(numbers[0], 0)])
    while queue:
        # No early exit when current > result
```
**Suggestion**: Add pruning when `current > result` (since all operations only increase values).

#### Day 9 Part 2 - O(n²) File Movement
```python
# Linear search for gaps on each file iteration
gap_idx = disk_map.index(None)
```
**Suggestion**: Use a sorted data structure (e.g., interval tree or segment tree) to find gaps in O(log n).

#### Day 16 Part 2 - Storing Full Paths in Priority Queue
```python
pq = [(0, start[0], start[1], start_dir, {(start[0], start[1])})]  # path stored
```
**Suggestion**: Memory-intensive. Consider backtracking from the end instead of storing paths forward.

---

## 💡 Style Recommendations

### 1. Remove Unused Imports
```python
# Day 5 part1.py - defaultdict is imported but never used
from collections import defaultdict  # ❌ Unused

# Day 8 part1/part2.py - deque is imported but never used
from collections import deque, defaultdict  # ❌ deque unused
```

### 2. Use Type Hints
Consider adding type hints for better documentation and IDE support:
```python
# Before
def is_minor_increase(row):
    ...

# After
def is_minor_increase(row: list[int]) -> bool:
    ...
```

### 3. Consolidate Duplicate Code
Days 5, 6 have duplicate helper functions between part1 and part2. Consider:
- Creating a shared `utils/` module for each day, OR
- Combining both parts into a single file with a `main()` function

### 4. Constants at Module Level
```python
# Day 14 - Good practice!
BOARD_WIDTH = 101
BOARD_HEIGHT = 103
```
Apply this pattern consistently across all solutions.

### 5. Docstrings for Complex Functions
```python
def dijkstra(board, start):
    """
    Find shortest path and all tiles in optimal paths.
    
    Args:
        board: 2D grid with walls ('#'), start ('S'), and end ('E')
        start: Tuple (row, col) of starting position
        
    Returns:
        Tuple of (minimum_score, set_of_optimal_tiles)
    """
```

---

## 🔧 Specific Improvements

### Day 2: Simplify with `all()` and `pairwise()`
```python
# Current
def is_minor_increase(row):
    for i in range(len(row) - 1):
        diff = row[i + 1] - row[i]
        if diff < 1 or diff > 3:
            return False
    return True

# Improved (Python 3.10+)
from itertools import pairwise

def is_minor_increase(row):
    return all(1 <= b - a <= 3 for a, b in pairwise(row))
```

### Day 4: Use `enumerate()` Consistently
```python
# Current style mixes index and enumerate
for i in range(len(parsed_input)):
    for j in range(len(parsed_input[i])):

# More Pythonic
for i, row in enumerate(parsed_input):
    for j, cell in enumerate(row):
```

### Day 8: Global Variable Usage
```python
# Current: Uses global 'board' variable in function
def compute_new_positions(x1, y1, x2, y2):
    ...
    if new_x >= 0 and new_x < len(board) ...  # ❌ Global reference

# Better: Pass dimensions as parameters
def compute_new_positions(x1, y1, x2, y2, height, width):
    ...
```

---

## 📊 Overall Assessment

| Category | Rating | Notes |
|----------|--------|-------|
| **Correctness** | ⭐⭐⭐⭐ | 2 bugs found, otherwise solid |
| **Code Quality** | ⭐⭐⭐⭐ | Clean and readable |
| **Performance** | ⭐⭐⭐⭐ | Good algorithm choices |
| **Style** | ⭐⭐⭐ | Minor improvements possible |
| **Organization** | ⭐⭐⭐⭐⭐ | Excellent project structure |

**Overall: Great work! 🎉**

---

## 🎯 Quick Wins (Priority Fixes)

1. ❗ Fix the `blink` → `simulate_blink` typo in Day 11 Part 2
2. ❗ Add `min_time_saved = 100` definition in Day 20 Part 2
3. Remove unused imports for cleaner code
4. Add pruning to Day 7 BFS for ~30% speedup

---

## 🏆 Favorite Solutions

1. **Day 13 Part 2** - Elegant mathematical solution using Cramer's Rule
2. **Day 5 Part 2** - Clean topological sort implementation  
3. **Day 10 Part 2** - Efficient DP memoization
4. **Day 17** - Well-structured virtual machine implementation

Keep up the excellent work! 🎄
