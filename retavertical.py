import cairo

WIDTH, HEIGHT = 400, 400
surface = cairo.ImageSurface(cairo.FORMAT_RGB24, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

ctx.set_source_rgb(1, 1, 1)
ctx.paint()

ctx.set_source_rgb(0, 0, 0)
ctx.set_line_width(8)
ctx.move_to(200, 50)
ctx.line_to(200, 350)
ctx.stroke()

surface.write_to_png("retavertical.png")
