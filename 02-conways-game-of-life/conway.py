import random
import time
Width=10
Height=10
CELLS=20

grid = [[0 for i in range(Width)] for i in range(Height)]


cells=set()

while len(cells)<CELLS:
    cells.add((random.randint(0,Width-1),random.randint(0, Height-1)))

for x,y in cells:
    grid[y][x] = 1

def format(n):
    if n == 0:
        return "."
    else:
        return "#"
        
def printgrid():
    print("\n   "+" ".join(str(i) for i in range(Width)))
    for y in range(Height):
        print(f"{y:2} ", end="")
        for x in range(Width):
            print(f"{format(grid[y][x])} ", end="")
        print()

for i in range(10):
    print(f"\n\ngeneration: {i}")
    printgrid()
    time.sleep(1) #pauses for 1 second before the next frame
    
    #make a blank canvas for the next generation
    next_grid = [[0 for i in range(Width)] for i in range(Height)]
    
    for y in range(Height):
        for x in range(Width):
            
            #count living neighbors
            neighbors = 0
            for dy in (-1,0,1):
                for dx in (-1,0,1):
                    if dx==0 and dy==0:
                        continue #skip checking the cell itself
                    
                    nx,ny = x+dx, y+dy
                    #make sure neighbor is actually inside the map boundaries
                    if 0<=nx<Width and 0<=ny<Height:
                        if grid[ny][nx] == 1:
                            neighbors += 1
            
            #apply game rules to the next_grid
            if grid[y][x] == 1:
                if neighbors < 2 or neighbors > 3:
                    next_grid[y][x] = 0 #dies
                else:
                    next_grid[y][x] = 1 #survives
            elif grid[y][x] == 0:
                if neighbors == 3:
                    next_grid[y][x] = 1 #born
                    
    grid = next_grid #swap the old grid for the new one


