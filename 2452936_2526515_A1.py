"""
Turab Erkin Akdeniz - Kaan Kırgıl
"""

# survival map
graph = {
    'S': {'C1': 99, 'F': 80},
    'F': {'C2': 97},
    'C1': {'E': 211},
    'C2': {'E': 101},
    'E': {}
}

Challenge2MapFile = "challenge2Map.txt"

def isSafe(g, p):
    # for the left bank, prisoners cannot higher than guards
    if 0 < g < p: 
        return False
    # for the right bank, prisoners cannot higher than guards
    if 0 < (3 - g) < (3 - p): 
        return False
    return True

def heuristicChallenge(state):
    # admissible heuristic function
    g, p, b = state
    return (g + p) / 2

def solveChallenge1():
    # (left guards, left prisoners, boat position)
    # boat position: 1 -> left bank, 0 -> right bank
    startState = (3, 3, 1)
    goalState = (0, 0, 1)

    # priority_queue: (fCost, gCost, currentState, path)
    pq = [(heuristicChallenge(startState), 0, startState, [startState])]
    visited = []

    print("\n--- Challenge 1: Guards and Prisoners (A*) Starting ---")

    while pq:
        pq.sort()
        f, gCost, current, path = pq.pop(0)

        if current in visited:
            continue
        visited.append(current)

        print(f"Expanding State: {current}")
    
        if current == goalState:
            print(f"Challenge 1 Solved! Path: {path}")
            return True

        gLeft, pLeft, b = current
        # possible moves
        moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]

        for moveG, moveP in moves:
            if b == 1:
                # boat is on the left bank
                newState = (gLeft - moveG, pLeft - moveP, 0)
            else:
                # boat is on the right bank
                newState = (gLeft + moveG, pLeft + moveP, 1)

            if newState[0] == 0 and newState[1] == 0:
                # goalState
                newState = (0, 0, 1)

            if 0 <= newState[0] <= 3 and 0 <= newState[1] <= 3:
                # check and add to queue with calculating cost
                if isSafe(newState[0], newState[1]) and newState not in visited:
                    newPath = path + [newState]
                    h_n = heuristicChallenge(newState)
                    g_n = gCost + 1
                    pq.append((g_n + h_n, g_n, newState, newPath))
    
    print("Lara could not find the exit in the challenge..")
    return False

def loadChallenge2Map(fName):
    graph = {}
    pos = {}
    madScientistRooms = []
    exitRoom = None

    file = open(fName, "r")
    lines = file.readlines()
    file.close()

    for rawLine in lines:
        line = rawLine.strip()

        if line == "":
            continue

        parts = line.split()
        firstWord = parts[0].lower()

        if firstWord == "mad":
            # mad scientist room is added to list
            madRoom = parts[-1]
            if madRoom not in madScientistRooms:
                madScientistRooms.append(madRoom)
        elif firstWord == "exit":
            # exit gate
            exitRoom = parts[-1]
        else:
            # rooms info
            room = parts[0]
            row = int(parts[1])
            col = int(parts[2])
            neighbors = parts[3:]

            pos[room] = (row, col)
            graph[room] = neighbors

    return graph, pos, madScientistRooms, exitRoom

def manhattanDistance(roomA, roomB, pos):
    # sum of the moves of horizontal and vertical
    rowA, colA = pos[roomA]
    rowB, colB = pos[roomB]
    return abs(rowA - rowB) + abs(colA - colB)

def greedyBestFirstSearch(graph, pos, start, goal):
    frontier = [[manhattanDistance(start, goal, pos), [start]]]
    expanded = []

    while frontier:
        # list from smallest to highest value in searching 
        frontier.sort()
        heuristicValue, path = frontier.pop(0)
        current = path[-1]

        if current in expanded:
            continue

        expanded.append(current)
        print(f"Expanding Room: {current} with h={heuristicValue}")

        if current == goal:
            return path, expanded

        for neighbor in graph.get(current, []):
            # check neighbors of current room and add
            if neighbor not in expanded:
                newPath = list(path)
                newPath.append(neighbor)
                
                h_n = manhattanDistance(neighbor, goal, pos)
                frontier.append([h_n, newPath])

    return None, expanded

def solveChallenge2():
    print("\n--- Challenge 2: Labyrinth Search (Greedy Best-First) Starting ---")

    try:
        graph, pos, madScientistRooms, exitRoom = loadChallenge2Map(Challenge2MapFile)
    except FileNotFoundError:
        print(f"Challenge 2 map file could not be found: {Challenge2MapFile}")
        return False

    startRoom = "A2"

    if not madScientistRooms or exitRoom is None:
        print("Mad scientist room or exit room is missing in the map file.")
        return False

    if startRoom not in graph:
        print("Start room A2 is missing in the map file.")
        return False

    print(f"Map loaded from {Challenge2MapFile}")
    print(f"Start Room: {startRoom}")
    print(f"Exit Room: {exitRoom}")
    print(f"Mad Scientist Rooms: {madScientistRooms}")

    for madScientistRoom in madScientistRooms:
        # check mad scientist room
        if madScientistRoom == startRoom:
            print(f"Invalid mad scientist room: {madScientistRoom}")
            return False

        if madScientistRoom not in graph:
            print(f"Mad scientist room is missing in the map file: {madScientistRoom}")
            return False

        print(f"\nSearching for mad scientist in {madScientistRoom}")

        pathToScientist, expandedToScientist = greedyBestFirstSearch(
            graph, pos, startRoom, madScientistRoom)

        if not pathToScientist:
            print("Lara could not find the mad scientist.")
            return False

        print(f"Path to mad scientist: {' -> '.join(pathToScientist)}")
        print(f"Expanded rooms: {expandedToScientist}")

        # find exit after checking
        pathToExit, expandedToExit = greedyBestFirstSearch(
            graph, pos, madScientistRoom, exitRoom)

        if not pathToExit:
            print("Lara found the mad scientist but could not reach the exit.")
            return False

        print(f"Path to exit: {' -> '.join(pathToExit)}")
        print(f"Expanded rooms: {expandedToExit}")

    return True

def ucs(graph, start, goal):
    # priority queue 
    pq = [[0, [start]]]
    visited = []
    
    print("\n--- UCS Algorithm Started ---")
    
    while pq:
        #sorting from cheapest cost to the most expensive one
        pq.sort() 
        cost, path = pq.pop(0)
        node = path[-1]
        
        if node not in visited:
            print(f"Expanding {node}")
            
            if node == 'C1':
                print(f"Expanding {node}.. Moving to challenge 1")
                if not solveChallenge1(): return None, 0
            elif node == 'C2':
                print(f"Expanding {node}.. Moving to challenge 2")
                if not solveChallenge2(): return None, 0
                
            if node == goal:
                return path, cost
            
            visited.append(node)
            
            # calculate total cost with neighbors
            for neighbor, neighborCost in graph.get(node, {}).items():
                if neighbor not in visited:
                    newPath = list(path)
                    newPath.append(neighbor)
                    newCost = cost + neighborCost
                    pq.append([newCost, newPath])
                    
    return None, float('inf')

def bfs(graph, start, goal):
    # to make a list
    queue = [[start]]
    visited = []
    challenge1Done = False
    challenge2Done = False
    
    print("\n--- BFS Algorithm Started ---")
    
    while queue:
        # FIFO
        path = queue.pop(0)
        node = path[-1]
        
        if node not in visited:
            print(f"Expanding {node}")
            
            if node == 'C1':
                print(f"Expanding {node}.. Moving to challenge 1")
                if not solveChallenge1():
                    return None, []
                challenge1Done = True
            elif node == 'C2':
                print(f"Expanding {node}.. Moving to challenge 2")
                if not solveChallenge2():
                    return None, []
                challenge2Done = True
                
            if node == goal:
                if not challenge2Done:
                    print("BFS reached the goal before visiting C2. Running Challenge 2 separately.")
                    if not solveChallenge2():
                        return None, []
                return path, visited
            
            visited.append(node)
            
            # add neighbors to the end of list 
            for neighbor in graph.get(node, {}):
                newPath = list(path)
                newPath.append(neighbor)
                queue.append(newPath)
                
    return None, visited

if __name__ == "__main__":
    print("Welcome to Agent Lara's Rescue Mission -> choose the Algorithm to Apply:")
    print("1) UCS\n2) BFS")

    choice = input("Choice: ")

    if choice == '1':
        path, cost = ucs(graph, 'S', 'E')
        if path:
            print(f"Solution path {'->'.join(path)}")
        else:
            print("No valid path found.")
    elif choice == '2':
        path, visited = bfs(graph, 'S', 'E') 
        if path:
            print(f"Solution path {'->'.join(path)}")
        else:
            print("No valid path found.")
    else:
        print("Invalid choice! Please run again and select 1 or 2.")
