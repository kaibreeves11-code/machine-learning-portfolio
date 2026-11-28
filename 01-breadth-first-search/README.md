**Breadth First Search Maze Solver**

--Overview--

Breadth First Search algorithm that finds the fastest path from a starting point to the exit in a maze.

--How It Works--

The queue acts like a line of go-carts, where the function findend() acts like a supervisor that organizes the queue.
From the starting position, the function checks which directions are available. The function then gives each direction to a go-cart which gets in line.
Once a go-cart reaches the start of the line, it follows the directions it was given, then receives a call from the supervisor of the queue asking what directions it has found. The supervisor then clones the directions from that cart, and adds the new directions found on the end.
For example, if a cart with the directions L,U found the directions U,R, the carts L,U,U and L,U,R would be added to the back of the line.
This process repeats until the supervisor calls a cart and it has reached the end. The supervisor then prints out the instructions on that cart as the solution to the maze.

--What I Learned--
- I learned about basic search algorithms.
- I learned about discovering efficient solutions to unique problems.

Tutorial Credit: Tech With Tim - https://www.youtube.com/watch?v=hettiSrJjM4&t=1s
