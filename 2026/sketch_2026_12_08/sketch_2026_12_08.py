import py5

def setup():
    py5.size(400, 400)
    py5.rect_mode(py5.CENTER)
    py5.frame_rate(10)

def draw():
    py5.background('k')
    py5.translate(200, 200)
    for i in range(7):
        s = py5.random_choice((0, 1)) 
        draw_led(i, s)

def key_pressed():
    py5.save_frame('####.png')

def draw_led(i, state):
    """
      0
    1   2
      3
    4   5
      6
    """
    H = 150
    W = 125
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