# AI Search Algorithms – Lara's Rescue Mission

This project was developed as part of an Artificial Intelligence course. It simulates a rescue mission where an agent named **Lara** navigates through different environments using classical search algorithms.

The project combines graph search techniques with two embedded AI challenges that must be solved before reaching the final destination.

---

## Features

- Uniform Cost Search (UCS)
- Breadth-First Search (BFS)
- A* Search
- Greedy Best-First Search
- Manhattan Distance Heuristic
- Graph-based navigation
- File-based map loading
- State-space search
- Priority Queue implementation

---

## Challenges

### Challenge 1 – Guards and Prisoners

The classic **Guards and Prisoners** problem is solved using the **A\*** search algorithm.

Features:

- Safe state validation
- Admissible heuristic
- State-space exploration
- Optimal path finding

---

### Challenge 2 – Labyrinth Search

The second challenge requires Lara to navigate a labyrinth, locate the mad scientist, and safely reach the exit.

The solution uses **Greedy Best-First Search** with the Manhattan Distance heuristic.

---

## Technologies

- Python
- Graph Theory
- Artificial Intelligence
- Search Algorithms
- Heuristic Functions

---

## Algorithms Used

- Breadth-First Search (BFS)
- Uniform Cost Search (UCS)
- A* Search
- Greedy Best-First Search

---

## Project Structure

```
AI_Search_Algorithms/
│
├── main.py
├── challenge2Map.txt
└── README.md
```

---

## How to Run

Clone the repository and execute:

```bash
python main.py
```

Then select one of the available algorithms:

```
1 - Uniform Cost Search
2 - Breadth-First Search
```

---

## Learning Outcomes

This project was developed to practice:

- Classical AI search algorithms
- Heuristic search
- Graph traversal
- State-space modeling
- Pathfinding techniques
- Problem solving with Artificial Intelligence

---