from itertools import product

import py5
from shapely import Polygon
import numpy as np

W, H = 100, 100
M = 10
N = 8
PTS = np.array([
    [M + 30, M + 30],     
    [M + W, M],     
    [M + W + 66, M + H + 66],     
    [M, M + H],     
])
pts = PTS.copy()

def setup():
    py5.size(400, 400)
 
def draw():
    py5.background(0)
    py5.stroke(255)
    py5.fill(128, 100)
    py5.stroke_weight(2)

    py5.translate(0, 150)
    p = Polygon(pts)
    po = p.buffer(-15).buffer(25)
    pa = p.buffer(-15).buffer(5, join_style='round')
    py5.shape(po - pa)
    draw_in_red(p)
    
    py5.translate(100, -150)
    po = p.buffer(-10).buffer(20, join_style='bevel')
    pb = p.buffer(-20).buffer(10, join_style='bevel')
    py5.shape(po - pb)
    draw_in_red(p)

    py5.translate(100, 200)
    po = p.buffer(10, join_style='mitre')
    pc = p.buffer(-20).buffer(10, join_style='mitre')
    py5.shape(po - pc)
    draw_in_red(p)


def draw_in_red(p):
    with py5.push_style():
        py5.no_fill()
        py5.stroke('r')
        py5.stroke_weight(2)
        py5.shape(p)


def key_pressed():
    if py5.key == 's':
        py5.save_frame('out.png')
    
     
py5.run_sketch(block=False)
