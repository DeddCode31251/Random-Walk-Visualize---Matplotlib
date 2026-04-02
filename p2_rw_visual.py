import matplotlib.pyplot as plt
from p1_random_walks import RandomWalk
import random

# Keep Making new walks, as long as the program is active
while True:
    # Make Random Walk
    rw = RandomWalk(50_000)
    rw.fill_walk()

    # Plot the points in the walk.
    plt.style.use('ggplot')
    fig, ax = plt.subplots(figsize=(15,9), dpi=1280)
    point_numbers = range(rw.num_points)
    ax.scatter(rw.x_values, rw.y_values, s=1, c = point_numbers, cmap = plt.cm.Blues, edgecolors = 'none')

    # Emphasize the first and last points.
    ax.scatter(0,0, c='green',edgecolors='none', s=100)
    ax.scatter(rw.x_values[-1],rw.y_values[-1],c='red',edgecolors='none',s=100)

    #Remove Axis.
    ax.get_xaxis().set_visible(False)
    ax.get_yaxis().set_visible(False)
    
    # Generate a random integer for the filename
    random_img = random.randint(1, 10**6)

    plt.savefig(f'imgs/RandomWalk{random_img}.png', bbox_inches='tight')
    plt.show()

    keep_running = input("Make another walk? (y,n)")
    if keep_running == 'n':
        break
