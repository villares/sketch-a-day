import py5
from py5 import sin, cos, radians, sqrt, PI


def setup():
    py5.size(400, 400)
 
def draw():
    py5.background(0)
    py5.fill(64)
    num = 12
    R = py5.width / num
    largura = R * 1.5
    altura = R * py5.sqrt(3) 
    for fila in range(num):
        for coluna in range(num):  # 0, 1, ... 9
            x = (coluna * largura)
            y = (fila * altura
                    + (altura / 2 if coluna % 2 else 0))
            hex(x, y, R, PI / 3  + PI if fila % 2 == 0  else 0)

def hex(xc, yc, L, rot=0):
    py5.fill(0, 100, 200)
    tile(xc, yc, L, rot - PI / 3)
    py5.fill(200, 200, 0)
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
