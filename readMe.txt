Task 1: Survival Map Questions

1) Which path passes through the safe house (F)?
Answer: S -> F -> C2 -> E.

2) Which algorithm (BFS or UCS) reaches the goal with fewer expansions?
Answer: Because UCS looks at the cost, it takes 3 expansion for UCS; however it takes 2 expansion for the BFS. So, the answer is BFS.

3) Does passing through the safe house always lead to an optimal solution? (Explain.)
Answer: No. If the total cost (278) is lower than bigger cost in that graph at the other side (310), there can be seen not to pass through the safe house.

4) Compare the solution paths returned by BFS and UCS.
Answer: BFS returns the path with the fewest steps (S-C1-E), ignoring costs. UCS returns the path with the minimum total cost (S-F-C2-E), involving more nodes.

)) Formulate the problem correctly using proper problem formulation items. 
State Space:  (G, P, B), where G and P in {0, 1, 2, 3}. G and P are guards and prisoners. B in {0, 1} which represents boats position 1 for left and 0 for right
Initial State: (3, 3, 1)
Goal State: (0, 0, 1)
Actions: (mg, mp): {(1,0), (2,0), (0,1), (0,2), (1,1)}
Transition Model: If B=1: (G-mg, P-mp, 0), If B=0: (G+mg, P+mp, 1)
Action Cost: each boat crossing cost 1 unit

Challenge 1: Guards and Prisoners Questions

1) What makes a state invalid in this problem?
Answer: If the number of prisoners is more than the guards on the left or right side of the river, provided there is at least a guard.

2) Why must the heuristic be admissible?
Answer: Heuristic shows an estimation about states cost(not exact cost), which is used in A* algorithm to find the optimal solution.

3) What happens if your heuristic overestimates?
Answer: If the heuristic overestimates, A* is no longer optimal path because it thinks the shortest path is more expensive.


Challenge 2: Labyrinth Search Questions

1) Is Greedy Best-First Search guaranteed to find the optimal?
Answer: No. Greedy Best-First Search is not to be optimal because it only considers the cost to the goal (h(n)). 

2) How does the heuristic affect node expansion?
Answer: The heuristic helps to search by looking to nodes that appear closer to the goal. A good heuristic reduces the number of nodes expanded by heading directly toward to target.

3) What happens if nodes are expanded more than once?
Answer: Expanding nodes more than once leads to redundant calculations and can potentially cause the algorithm to fall into infinite loops if cycles exist in the graph.