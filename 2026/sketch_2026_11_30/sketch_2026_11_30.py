import py5
from py5 import sin, cos, radians, sqrt, PI


def setup():
    py5.size(400, 400)
 
def draw():
    py5.background(0)
    py5.fill(64)
    py5.no_stroke()
    py5.circle(200, 200, 200)
    py5.fill(0, 200, 2s00)
    tile(200, 200, 100, - PI / 3)
    py5.fill(200, 200, 0)
    tile(200, 200, 100, PI - PI / 3)   


def tile(xc, yc, L, rot=0):
    with py5.begin_closed_shape():
        for i in range(4):
            r =  L  #* sqrt(3) # (L√3)/2 * 2
            ang = i * radians(60) + PI + rot
            x = xc + r * cos(ang)
            y = yc + r * sin(ang)
            py5.vertex(x, y)
    
def key_pressed():
    if py5.key == 's':
        py5.save_frame('out.png')
    
     
py5.run_sketch(block=False)
