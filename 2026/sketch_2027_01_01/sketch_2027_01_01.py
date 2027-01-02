import py5

N = 60
modulos = []
dentro = True
ns = 0.0025


def setup():
    py5.size(600, 600)
    py5.color_mode(py5.CMAP, 'viridis', 255)
    py5.rect_mode(py5.CENTER)
    init()
    
def init():
    modulos.clear()
    w = py5.width / N
    for i in range(N):
        for j in range(N):
            y = w * j + w / 2
            modulos.append(Modulo(i, j, w))
            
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
    elif py5.key == ' ':
        py5.os_noise_seed(py5.frame_count)  
        init() 



class Modulo:
     
    def __init__(self, i, j, w):
        self.x = w * i + w / 2
        self.y = w * j + w / 2
        self.w = w
        
    def display(self):
        x, y, hw = self.x, self.y, self.w / 2
        self.r = int(py5.remap(
                py5.os_noise(x * ns, y * ns, 5 * py5.frame_count * ns),
                -1, 1, 0, 3.9))
        py5.push_matrix()
        py5.translate(x, y)
        py5.rotate(self.r * py5.HALF_PI)
        py5.no_stroke()
        py5.fill(self.r * 64 + 64)
        py5.square(0, 0, self.w)
        py5.fill(self.r * 64)
        py5.triangle(-hw,  hw,
                      hw,  hw, 
                      hw, -hw)
        py5.fill('w') 
        py5.text_align(py5.CENTER, py5.CENTER)
        #py5.text(self.r, 0, 0)
        py5.pop_matrix()



py5.run_sketch()

