# FSAI Path Planning Task for Candidate Filtering

## Objective
Design and implement a path planning algorithm for an autonomous Formula Student vehicle to navigate a 2D occupancy grid-based racetrack from a start point to a goal point. The task is divided into two sections: a simple map with no obstacles and a map with obstacles. This evaluates your problem-solving skills, algorithmic thinking, and ability to handle path planning for autonomous vehicles.

## Problem Statement
You are given a 2D occupancy grid representing a racetrack, where:
- The grid is of size `M x N`, where `M` and `N` are positive integers (1 ≤ M, N ≤ 50 for this task).
- Each cell is either:
  - **Free** (denoted by `0`), where the vehicle can move.
  - **Obstacle** (denoted by `1`), which the vehicle cannot pass through.
- The vehicle starts at a given position `(start_x, start_y)` and must reach a goal position `(goal_x, goal_y)`.
- The vehicle can move in four directions: up, down, left, or right (no diagonal moves).
- The goal is to find the shortest path (in terms of the number of moves) from start to goal, avoiding obstacles. If no path exists, indicate so.

## Task Requirements
1. **Input**:
   - A 2D grid (list of lists) representing the racetrack (`0` for free, `1` for obstacles).
   - Start coordinates `(start_x, start_y)` and goal coordinates `(goal_x, goal_y)`.
   - Assume inputs are valid: start and goal positions are within bounds, and start is on a free cell (`0`).

2. **Output**:
   - A list of coordinates `[(x1, y1), (x2, y2), ...]` representing the shortest path from start to goal, including both start and goal points.
   - If no path exists, return an empty list `[]`.

3. **Constraints**:
   - Moves are restricted to adjacent free cells (up, down, left, right).
   - The path should minimize the number of moves.
   - Handle edge cases (e.g., no path, start and goal at the same position).

4. **Programming Language**:
   - Use any programming language for implementation (preferably Python or C++), aligning with Formula Student AI's prototyping needs.

5. **Evaluation Criteria**:
   - **Correctness**: Correctly finds the shortest path or returns an empty list if no path exists.
   - **Efficiency**: Uses an efficient algorithm.
   - **Code Quality**: Well-structured, readable code with comments explaining the approach.
   - **Robustness**: Handles edge cases effectively.

## Section 1: Simple Map (No Obstacles)
Navigate a 5x5 grid with no obstacles from start to goal.

### Map
```
Grid:
[
  [0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0],
  [0, 0, 0, 0, 0]
]
Start: (0, 0)
Goal: (4, 4)
```

### Expected Output
```
[(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (1, 4), (2, 4), (3, 4), (4, 4)]
```
*Note*: Multiple shortest paths exist (e.g., moving down first then right). Any valid shortest path is acceptable.

## Section 2: Map with Obstacles
Navigate a 5x5 grid with obstacles from start to goal.

### Map
```
Grid:
[
  [0, 0, 0, 1, 0],
  [1, 1, 0, 1, 0],
  [0, 0, 0, 0, 0],
  [0, 1, 1, 1, 0],
  [0, 0, 0, 0, 0]
]
Start: (0, 0)
Goal: (4, 4)
```

### Expected Output
```
[(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 3), (2, 4), (3, 4), (4, 4)]
```

### Explanation
The vehicle starts at `(0, 0)`, moves right to `(0, 1)`, right to `(0, 2)`, down to `(1, 2)`, down to `(2, 2)`, right to `(2, 3)`, right to `(2, 4)`, down to `(3, 4)`, and down to `(4, 4)`, avoiding obstacles (`1`).

## Submission Instructions
1. Implement a Python function `find_path(grid, start, goal)` that takes the grid, start coordinates (tuple), and goal coordinates (tuple) as input and returns the path as a list of coordinate tuples.
2. Test your function on both Section 1 and Section 2 maps. Include a test case where no path exists (e.g., goal blocked by obstacles).
3. Provide a brief explanation (in comments or a separate `.txt`/`.md` file) of your algorithm and why it suits this task.
4. Submit your code as a `.py` file and any documentation as a `.txt` or `.md` file.

## Sample Starter Code
```python
def find_path(grid, start, goal):
    # Implement your path planning algorithm here
    # Input: grid (list of lists), start (tuple), goal (tuple)
    # Output: list of coordinate tuples representing the shortest path
    pass

# Test cases
# Section 1: No obstacles
grid1 = [
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0]
]
start1 = (0, 0)
goal1 = (4, 4)
print("Section 1:", find_path(grid1, start1, goal1))

# Section 2: With obstacles
grid2 = [
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0]
]
start2 = (0, 0)
goal2 = (4, 4)
print("Section 2:", find_path(grid2, start2, goal2))

# Test case: No path exists
grid3 = [
    [0, 0, 0, 1, 0],
    [1, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 1, 0, 0]
]
start3 = (0, 0)
goal3 = (4, 4)
print("No path test:", find_path(grid3, start3, goal3))  # Expected: []
```

## Recommended Approach
- Consider **A* algorithm** with Manhattan distance heuristic for potential efficiency in the obstacle map.
- Ensure the solution checks valid moves and handles unreachable goals.

## Bonus (Optional)
- Visualize the path using `matplotlib` to plot the grid and path.


Good luck, and demonstrate your path planning skills for Formula Student AI!