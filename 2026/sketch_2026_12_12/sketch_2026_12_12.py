from itertools import product

import numpy as np
from scipy.spatial.distance import pdist, squareform
from scipy.sparse.csgraph import minimum_spanning_tree
import py5
import shapely

MARGIN = 50
N = 16
R = 0
RV = 0.05
dragged = None
save_p = False

def setup():
    py5.size(600, 600)
    py5.stroke_join(py5.ROUND)
    start()
    
def start():
    global nodes, mst_edges, shp
    w = (py5.width - MARGIN * 2) / N
    xs = [w / 2 + MARGIN + i * w + py5.random(-1, 1) * 0
           for i in range(N)]
    ys = [w / 2 + MARGIN + j * w + py5.random(-1, 1) * R * j
       for j in range(N)]
    nodes = np.array([(x + py5.random(-1, 1) * RV * k,
                       y + py5.random(-1, 1) * RV * k)
                      for k, (y, x) in enumerate(product(ys, xs))])
    update_viz()


def path_distance(route, nodes):
    coords = nodes[route]
    coords_shifted = np.roll(coords, 1, axis=0)
    return np.sum(np.linalg.norm(coords - coords_shifted, axis=1))

def two_opt_swap(route, i, k):
    return np.concatenate((route[:i], route[k:i-1:-1], route[k+1:]))

def two_opt_tsp(nodes, improvement_threshold=0.2):
    route = np.arange(nodes.shape[0])
    improvement_factor = 1
    best_distance = path_distance(route, nodes)
    while improvement_factor > improvement_threshold:
        distance_to_beat = best_distance
        for swap_first in range(1, len(route)-2):
            for swap_last in range(swap_first+1, len(route)):
                new_route = two_opt_swap(route, swap_first, swap_last)
                new_distance = path_distance(new_route, nodes)
                if new_distance < best_distance:
                    route = new_route
                    best_distance = new_distance
        improvement_factor = 1 - best_distance / distance_to_beat
    return route

def update_viz():
    # Update TSP
    while not shapely.Polygon(nodes).is_simple:
        idxs = two_opt_tsp(nodes)
        nodes[:] = nodes[idxs]


def draw():
    global save_p
    py5.fill(200, py5.random(16, 32))
    py5.rect(0, 0, py5.width, py5.height)
    # TSP tour
    py5.stroke(0)
    py5.stroke_weight(2)
    py5.fill(255)
    
    if save_p:
        py5.begin_record(py5.SVG, '###.svg')
    with py5.begin_closed_shape():
        py5.vertices(nodes)
    if save_p:
        py5.end_record()
        save_p = False
    # Draw nodes
    py5.no_stroke()
    for x, y in nodes:
       if py5.dist(x, y, py5.mouse_x, py5.mouse_y) < 10:
            py5.fill(255, 0, 0)
            py5.circle(x, y, 10)

def mouse_dragged():
    global dragged
    for i, (x, y) in enumerate(nodes):
        if py5.dist(x, y, py5.mouse_x, py5.mouse_y) < 10:
            dragged = i
            break
    else:
        dragged = None
    
    if dragged is not None:
        x, y = nodes[dragged]
        dx = py5.mouse_x - py5.pmouse_x
        dy = py5.mouse_y - py5.pmouse_y
        new_x, new_y = x + dx, y + dy
        nodes[dragged] = new_x, new_y

def mouse_released():
    global dragged
    dragged = None
    update_viz()

def key_pressed():
    global save_p
    if py5.key == ' ':
        start()
    if py5.key == 's':
        py5.save_frame('###.png')
        save_p = True
        print('saved')

py5.run_sketch(block=False)
