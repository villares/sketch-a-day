import py5
from py5_tools import animated_gif
import numpy as np

W = 500
N = 40
elements = []
M = 7
k = 0

def setup():
    py5.size(W + 100, W + 100)
    py5.no_smooth()
    py5.color_mode(py5.CMAP, 'viridis', 20) 
    py5.no_stroke()
    py5.random_seed(3)
    for _ in range(N):
        x = py5.random(-W / 2, W / 2)
        y = py5.random(-W / 2, W / 2)
        d = py5.random(10, 50)    
        elements.append(np.array([x, y, d, x, y, d, x, y, d]))
        # current x, y, d, target x, y, d, original x, y, d
    animated_gif('out1.gif', frame_numbers=range(1, 500, 4), duration=4/60)

def draw():
    global k
    py5.background('k')
    py5.translate(W / 2 + 50, W / 2 + 50)
    amt = 0.02
    for i, element in enumerate(sorted(elements,
                                       key=lambda e:e[1]**2 + e[0]**2,
                                       reverse=True)):
        x, y, d, tx, ty, td, *_ = element
        for _ in range(M):
            py5.fill((i / 2) % 20)   # cor baseada no número da cópia rotacionada
            py5.rotate(np.pi * 2 / M)
            py5.circle(x, y, d)
            #py5.circle(-x, y, d)  # desativei o espelhamento
        new_x = py5.lerp(x, tx, amt)
        new_y = py5.lerp(y, ty, amt)
        new_d = py5.lerp(d, td, amt)
        element[:3] = new_x, new_y, new_d
    # sorteio de novas posições-alvo
    if py5.frame_count % 10 == 0:
        a, b, c = [elements[(k + offset) % N] for offset in range(3)]
        a[3:6] = b[6:]
        b[3:6] = c[6:]
        c[3:6] = a[6:]
        k += 1  
    
py5.run_sketch(block=False)

