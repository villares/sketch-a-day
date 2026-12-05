import py5
from py5 import sin, cos, radians, sqrt, PI


def setup():
    py5.size(400, 400)
    #py5.no_stroke()
    py5.stroke_weight(0.25)
    py5.color_mode(py5.CMAP, 'plasma_r', 400)
 
def draw():
    py5.background(0)
    py5.fill(64)
    num = 20
    R = py5.width / num
    largura = R * 1.5
    altura = R * py5.sqrt(3)
    i = 0 
    for fila in range(num):
        for coluna in range(num):
            x = (coluna * largura)
            y = (fila * altura
                    + (altura / 2 if coluna % 2 else 0))
            hex(x, y, R + 0.5,
                i * PI / 3,
                x, y)
            i += 2
            
def hex(xc, yc, L, rot=0, ca=255, cb=0):
    py5.fill(ca)
    tile(xc, yc, L, rot - PI / 3)
    py5.fill(cb)
    tile(xc, yc, L, rot + PI - PI / 3)   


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
