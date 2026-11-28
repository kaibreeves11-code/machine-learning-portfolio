import queue

def createmaze():
    maze=[]
    maze.append(["#","#","#","#","#"])
    maze.append(["#"," "," ","o","#"])
    maze.append(["#"," ","#"," ","#"])
    maze.append(["#","#"," "," ","#"])
    maze.append(["#"," "," "," ","#"])
    maze.append(["#","X","#","#","#"])
    return maze

def printmaze(maze, path=""):
    start = 0
    for r_idx, row in enumerate(maze):
        for x, pos in enumerate(row):
            if pos == "o":
                start = x
                start_row = r_idx
            
    i = start
    j = start_row
    pos = set()
    for move in path:
        if move == "L":
            i -= 1
        elif move == "R":
            i += 1
        elif move == "U":
            j -= 1
        elif move == "D":
            j += 1
        pos.add((j, i))
        
    for j_idx, row in enumerate(maze):
        for i_idx, col in enumerate(row):
            if (j_idx, i_idx) in pos and col not in ["o", "X"]:
                print("+ ", end="")
            else:
                print(col + " ", end="")
        print()
    
def valid(maze, moves):
    start = 0
    for r_idx, row in enumerate(maze):
        for x, pos in enumerate(row):
            if pos == "o":
                start = x
                start_row = r_idx
            
    i = start
    j = start_row  
    for move in moves:
        if move == "L":
            i -= 1
        elif move == "R":
            i += 1
        elif move == "U":
            j -= 1
        elif move == "D":
            j += 1
            
        if not (0 <= i < len(maze[0])) or not (0 <= j < len(maze)):
            return False
        
        elif maze[j][i] == "#":
            return False
    return True
        
def findend(maze, moves):
    if not moves:
        return False
        
    start = 0
    for r_idx, row in enumerate(maze):
        for x, pos in enumerate(row):
            if pos == "o":
                start = x
                start_row = r_idx
            
    i = start
    j = start_row
    for move in moves:
        if move == "L":
            i -= 1
        elif move == "R":
            i += 1
        elif move == "U":
            j -= 1
        elif move == "D":
            j += 1
                
    if maze[j][i] == "X":
        print("Found: " + moves)
        printmaze(maze, moves)
        return True
    return False

nums = queue.Queue()
nums.put("")
maze = createmaze()

while not nums.empty():
    add = nums.get()
    
    if findend(maze, add):
        break
        
    for j in ["L","R","U","D"]:
        put = add + j
        if valid(maze, put):
            nums.put(put)

