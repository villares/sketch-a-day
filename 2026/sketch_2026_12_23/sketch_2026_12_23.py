import py5
from py5_tools import animated_gif
import numpy as np

W = 600
N = 50
elements = []
M = 4
k = 0

def setup():
    py5.size(W, W)
    py5.color_mode(py5.CMAP, 'magma', 20)
    py5.no_stroke()
    for _ in range(N):
        x = py5.random(-W / 2, W / 2)
        y = py5.random(-W / 2, W / 2)
        d = py5.random(10, 50)    
        elements.append(np.array([x, y, d, x, y, d])) # current x, y, d and target x, y, d 
    animated_gif('out2.gif', frame_numbers=range(1, 500, 4), duration=4/60)


def draw():
    py5.background('k')  # black
    py5.translate(W / 2, W / 2)
    amt = 0.1
    for element in elements:
        x, y, d, tx, ty, td = element
        py5.fill((d - 10) // 2)  # colormap in range 0->80, d in range 10->90
        for _ in range(M):
            py5.rotate(np.pi * 2 / M)
            py5.circle(x, y, d)
            py5.circle(-x, y, d)
        new_x = py5.lerp(x, tx, amt)
        new_y = py5.lerp(y, ty, amt)
        new_d = py5.lerp(d, td, amt)
        element[:3] = new_x, new_y, new_d
    
    global k
    f = py5.frame_count
    if (f + k) % 25 == 0:
        element = elements[f % N]
        x = py5.random(-W / 2, W / 2)
        y = py5.random(-W / 2, W / 2)
        td = py5.random(10, 50) 
        element[3:] = tx, ty, td
        k += 1 
    
             
     
py5.run_sketch(block=False)

