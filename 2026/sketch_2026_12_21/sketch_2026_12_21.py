import py5

N = 50
elements = []

def setup():
    py5.size(600, 600)
    py5.color_mode(py5.CMAP, 'viridis_r', 80)
    py5.no_stroke()
    for _ in range(N):
        x = py5.random(py5.width)
        y = py5.random(py5.height)
        d = py5.random(10, 90)    
        elements.append([x, y, d, x, y, d]) # current x, y, d and target x, y, d 

def draw():
    py5.background('k')  # black
    amt = 0.1
    for element in elements:
        x, y, d, tx, ty, td = element
        py5.fill(d - 10, 200)  # colormap in range 0->80, d in range 10->90
        py5.circle(x, y, d)
        new_x = py5.lerp(x, tx, amt)
        new_y = py5.lerp(y, ty, amt)
        new_d = py5.lerp(d, td, amt)
        element[:3] = new_x, new_y, new_d
        
def key_pressed():
    if py5.key == 'r':
         for element in elements:
             tx = py5.random(py5.width)
             ty = py5.random(py5.height)
             td = py5.random(10, 90) 
             element[3:] = tx, ty, td 
     
py5.run_sketch(block=False)

