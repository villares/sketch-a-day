from itertools import product

import py5
from shapely import Polygon
import numpy as np
import trimesh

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
    py5.size(400, 400, py5.P3D)
    #py5.hint(py5.DISABLE_DEPTH_SORT)
 
def draw():
    py5.lights()
    py5.background(0)
    py5.stroke(255)
    py5.fill(128, 100)
    py5.no_fill()
    py5.stroke_weight(2)

    py5.translate(100, 100)
    p = Polygon(pts).buffer(30, join_style='bevel')
    po = p.buffer(30, quad_segs=1)
    pa = p.buffer(-30, quad_segs=1)
    f = po - pa
    m = trimesh.creation.extrude_polygon(f, -400)
    py5.shape(m)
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
