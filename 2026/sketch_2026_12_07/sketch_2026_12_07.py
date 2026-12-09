# Based on 
# https://en.wikipedia.org/wiki/File:Margaret_Hamilton_-_restoration.jpg
# 2284 x 2853
import py5

def setup():
    py5.size(761, 951)
    img = py5.load_image('MH.jpg')
    py5.rect_mode(py5.CENTER) 
    py5.background('w')
    py5.fill(0) 
    py5.no_stroke()
    n = 150
    d = py5.height / n
    for j in range(n):
        y = j * d + d / 2
        for i in range(n):
            x = i * d + d / 2
            py5.color_mode(py5.RGB)
            c = img.get_pixels(int(x * 3), int(y * 3))         
            b = py5.brightness(c)
            w = py5.remap(b, 255, 0 , 1, d)
            py5.color_mode(py5.CMAP, 'viridis', 255)
            py5.fill(b)
            py5.rect(x, y, w, w, 4) 
    py5.save_frame('out.png')
    
py5.run_sketch()