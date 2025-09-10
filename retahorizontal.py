import cairo 

WIDTH, HEIGHT = 96, 96
surface = cairo.ImageSurface(cairo.FORMAT_RGB24, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

ctx.set_source_rgb(1, 1, 1)
ctx.paint()

ctx.set_source_rgb(0, 0, 0)
ctx.set_line_width(4)
ctx.move_to(10, 48)
ctx.line_to(86, 48)
ctx.stroke()

surface.write_to_png("retahorizontal.png")
