import cairo

WIDTH, HEIGHT = 400, 400    
surface = cairo.ImageSurface(cairo.FORMAT_RGB24, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

ctx.set_source_rgb(1, 1, 1)
ctx.paint() 

ctx.set_source_rgb(0, 0, 0)
ctx.set_line_width(8)
ctx.rectangle(100, 100, 200, 200)
ctx.stroke()

surface.write_to_png("quadrado.png")
