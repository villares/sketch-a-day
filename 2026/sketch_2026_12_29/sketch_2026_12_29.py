import py5

N = 10
modulos = []
dentro = True
A = 'lightblue'
B = 'darkblue'


def setup():
    py5.size(600, 600)
    py5.color_mode(py5.CMAP, 'viridis', 255)
    py5.rect_mode(py5.CENTER)
    w = py5.width / N
    for i in range(N):
        x = w * i + w / 2
        for j in range(N):
            y = w * j + w / 2
            r = 0 #py5.random_choice((0, 1, 2, 3))
            modulos.append(Modulo(x, y, w, r))
            
def draw():
    py5.background(128)
    for m in modulos:
        m.display()
   
def mouse_pressed():
    for m in modulos:
        if m.mouse_over() and m.r == m.r_alvo:
                m.girar()

def key_pressed():
    if py5.key == 'r':
        for m in modulos:
            m.r_alvo = py5.random_choice((0, 1, 2, 3))
    elif py5.key == 's':
        py5.save_frame('####.png')


def mouse_exited():
    global dentro
    dentro = False

def mouse_entered():
    global dentro
    dentro = True

class Modulo:
    
    def __init__(self, x, y, w, r=0):
        self.x = x
        self.y = y
        self.w = w
        self.r = r
        self.r_alvo = r
        
    def display(self):
        x, y, hw = self.x, self.y, self.w / 2
        py5.push_matrix()
        py5.translate(x, y)
        py5.rotate(self.r * py5.HALF_PI)
        py5.no_stroke()
        py5.fill(self.r * 32)
        py5.square(0, 0, self.w)
        py5.fill(255 - self.r * 32)
        py5.triangle(-hw,  hw,
                      hw,  hw,
                      hw, -hw)
        if dentro and self.mouse_over(): 
            py5.stroke(255, 100, 100)
            py5.stroke_weight(4)
            py5.fill(255, 0, 0, 100)
            py5.square(0, 0, self.w - 4)
        py5.pop_matrix()
        if abs(self.r - self.r_alvo) > 0.05:
            self.r = py5.lerp(self.r, self.r_alvo, 0.5)
        else:
            self.r = self.r_alvo
        if self.r == 4:
            self.r_alvo = self.r = 0
        
    def mouse_over(self):
        mx, my = py5.mouse_x, py5.mouse_y
        x, y, hw = self.x, self.y, self.w / 2
        return (x - hw < mx < x + hw and
                y - hw < my < y + hw)
        
    def girar(self):
        self.r_alvo = self.r + 1  # 0, 1, 2, 3


py5.run_sketch()

