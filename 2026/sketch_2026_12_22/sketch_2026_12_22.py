import py5
from py5_tools import animated_gif

N = 50
elements = []
k = 0

def setup():
    py5.size(600, 600)
    py5.color_mode(py5.CMAP, 'plasma_r', 20)
    py5.no_stroke()
    for _ in range(N):
        x = py5.random(py5.width)
        y = py5.random(py5.height)
        d = py5.random(10, 90)    
        elements.append([x, y, d, x, y, d]) # current x, y, d and target x, y, d 
    animated_gif('out2.gif', frame_numbers=range(1, 500, 4), duration=4/60)


def draw():
    py5.background('k')  # black
    amt = 0.1
    for element in elements:
        x, y, d, tx, ty, td = element
        py5.fill((d - 10) // 4)  # colormap in range 0->80, d in range 10->90
        py5.circle(x, y, d)
        new_x = py5.lerp(x, tx, amt)
        new_y = py5.lerp(y, ty, amt)
        new_d = py5.lerp(d, td, amt)
        element[:3] = new_x, new_y, new_d
    
    global k
    f = py5.frame_count
    if (f + k) % 25 == 0:
        element = elements[f % N]
        tx = py5.random(py5.width)
        ty = py5.random(py5.height)
        td = py5.random(10, 90) 
        element[3:] = tx, ty, td
        k += 1
    
             
     
py5.run_sketch(block=False)

