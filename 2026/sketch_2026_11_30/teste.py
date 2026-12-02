
import py5
import shapely

def polys_from_text(
    words,
    font: py5.Py5Font,
    leading=None,
    alternate_spacing=False):
    """
    Produz uma lista de polígonos shapely a partir de um texto!
    """

    leading = leading or font.get_size()
    py5.text_font(font)
    space_width = py5.text_width(' ')
    results = []
    x_offset = y_offset = 0
    for c in words:
        if c == '\n':
            y_offset += leading
            x_offset = 0  # assuming left aligned text...
            continue
        glyph_pt_lists = [[]]
        c_shp = font.get_shape(c, 1)
        vs3 = [c_shp.get_vertex(i) for i in range(c_shp.get_vertex_count())]
        vs = set()
        for vx, vy, _ in vs3:
            x = vx + x_offset
            y = vy + y_offset
            glyph_pt_lists[-1].append((x, y))
            if (x, y) not in vs:
                vs.add((x, y))
            else:
                glyph_pt_lists.append([])  # will leave a trailling empty list
        if alternate_spacing:
            w = py5.text_width(c)
        else:
            w = c_shp.get_width() if vs3 else space_width
        x_offset += w
        polys = [shapely.Polygon(p) for p in glyph_pt_lists[:-1] if len(p) > 2]
        if polys:  # there are still empty glyphs at this point
            polys.sort(key=lambda p: p.area, reverse=True)            
            glyph_shapes = [polys[0]]
            for p in polys[1:]:
                # works on edge cases like â and ®
                for i, earlier in enumerate(glyph_shapes):
                    if earlier.contains(p):
                        glyph_shapes[i] = glyph_shapes[i].difference(p)
                        break
                else:   # the for-loop's else only executes after unbroken loops
                    glyph_shapes.append(p)
            results.extend(glyph_shapes)
    return results

        
def setup():
    py5.size(800, 800)

    t = 'Oi B008!\né o gnumundo®...\n' \
        'viva a ciberlândia!\n' \
        '◍◴❂⦲జ్ఞా'
  
    d_font = py5.create_font('SansSerif', 60)
    i_font = py5.create_font('Open Sans', 60)

    shapes = polys_from_text(
        t, d_font, alternate_spacing=True)
    py5.translate(100, 100)
    py5.shape(py5.convert_shape(shapely.MultiPolygon(shapes).buffer(2)))
        
py5.run_sketch(block=False)
