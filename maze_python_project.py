import numpy as np
import matplotlib.pyplot as plt
import random

size = 31
maze = np.ones((size, size))


dirs = [(0,1),(1,0),(0,-1),(-1,0)]
def carve(x, y):
    maze[x][y] = 0   

    plt.clf()
    plt.imshow(maze, cmap='Accent')
    plt.title("Maze")
    plt.axis("off")
    plt.pause(1*10**(-100))

    random.shuffle(dirs)

    for dx, dy in dirs:
        nx, ny = x + dx*2, y + dy*2

        if 1 <= nx < size-1 and 1 <= ny < size-1 and maze[nx][ny] == 1:
            maze[x+dx][y+dy] = 0
            carve(nx, ny)
            
carve(1,1)


