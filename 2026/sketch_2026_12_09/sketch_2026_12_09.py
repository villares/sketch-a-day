import py5
from random import choice
# I could use py5.random_choice(), but I'd rather not
# because later I might port this to MicroPython 

def setup():
    global step
    py5.size(400, 400)
    py5.rect_mode(py5.CENTER)
    py5.frame_rate(5)
    step = step_gen()

def draw():
    py5.background('k')
    py5.translate(200, 200)
    on_leds = next(step)
    for i in range(7):
        draw_led(i, i in on_leds)

def key_pressed():
    py5.save_frame('####.png')

def step_gen(head=0, tail=2):
    ns = {    # key (head, tail: [(next_head0, next_tail0), ...]
        (0, 2): [(1, 0)], (0, 1): [(2, 0)],
        (1, 0): [(3, 1), (4, 1)], (1, 3): [(0, 1)], (1, 4): [(0, 1)],
        (2, 0): [(3, 2), (5, 2)], (2, 3): [(0, 2)], (2, 5): [(0, 2)],
        (3, 1): [(2, 3), (5, 3)], (3, 2): [(1, 3), (4, 3)],
        (3, 4): [(2, 3), (5, 3)], (3, 5): [(1, 3), (4, 3)],
        (4, 1): [(6, 4)], (4, 3): [(6, 4)], (4, 6): [(3, 4), (1, 4)],
        (5, 2): [(6, 5)], (5, 3): [(6, 5)], (5, 6): [(3, 5), (2, 5)],
        (6, 4): [(5, 6)], (6, 5): [(4, 6)],
    }
    while True:
        head, tail = choice(ns[head, tail])
        yield head, tail
        
def draw_led(i, state):
    """
      0
    1   2
      3
    4   5
      6
    """
    H = 150
    W = 130
    pos = {
        0: ( 0,     -H,     W, W / 4), 
        1: (-H / 2, -H / 2, W / 4, W), 
        2: ( H / 2, -H / 2, W / 4, W), 
        3: ( 0,      0,     W, W / 4), 
        4: (-H / 2,  H / 2, W / 4, W), 
        5: ( H / 2,  H / 2, W / 4, W),
        6: ( 0,      H,     W, W / 4),
    }
    py5.fill(255 * state, 32, 64)
    py5.rect(*pos[i], W / 4)

py5.run_sketch()