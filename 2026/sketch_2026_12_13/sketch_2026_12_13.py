import py5
from py5 import sin, cos, radians, sqrt, PI

nsf = 0.003 # noise scale factor
nrf = 5 # noise rotation factor

def setup():
    py5.size(600, 600)
    #py5.no_stroke()
    py5.stroke_weight(0.25)
    py5.color_mode(py5.CMAP, 'plasma', py5.width)
 
def draw():
    py5.background(0)
    py5.fill(64)
    num = 25
    L = py5.width / num
    largura = L * 1.5
    altura = L * py5.sqrt(3)
    for fila in range(num):
        for coluna in range(num):
            x = (coluna * largura)
            y = (fila * altura
                    + (altura / 2 if coluna % 2 else 0))
            hex(x, y, L)
            
def hex(xc, yc, L, rot=0, ca=255, cb=0):
    n = (py5.os_noise(xc * nsf, yc * nsf) + 1) / 2 * 3
    rot = int(n) % 3 * PI / 3
    tile(xc, yc, L, rot - PI / 3)
    tile(xc, yc, L, rot + PI - PI / 3)   


def tile(xc, yc, L, rot=0):
    n = (py5.os_noise(xc * nsf, yc * nsf, rot * nsf * nrf) + 1) / 2 * py5.width
    py5.fill(n)
    
    
    with py5.begin_closed_shape():
        for i in range(4):
            ang = i * radians(60) + rot
            x = xc + L * cos(ang)
            y = yc + L * sin(ang)
            py5.vertex(x, y)
    
def key_pressed():
    if py5.key == 's':
        py5.save_frame('out###.png')
    
     
py5.run_sketch(block=False)

