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
    py5.fill(128)
    
    p = Polygon(pts)
    pa = p.buffer(-20).buffer(10, join_style='round')
    py5.shape(p - pa)
    py5.translate(100, 0)
    pb = p.buffer(-20).buffer(10, join_style='bevel')
    py5.shape(p - pb)
    py5.translate(100, 0)
    pc = p.buffer(-20).buffer(10, join_style='mitre')
    py5.shape(p - pc)
    py5.translate(-200, 200)
    py5.shape(p.buffer(10, join_style='round') - pa)
    py5.translate(100, 0)
    py5.shape(p.buffer(10, join_style='bevel') - pb)
    py5.translate(100, 0)
    py5.shape(p.buffer(10, join_style='mitre') - pc)



def key_pressed():
    if py5.key == 's':
        py5.save_frame('out.png')
    
     
py5.run_sketch(block=False)
