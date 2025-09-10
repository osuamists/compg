import cairo
import math

WIDTH, HEIGHT = 400, 400
surface = cairo.ImageSurface(cairo.FORMAT_RGB24, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

ctx.set_source_rgb(1, 1, 1) 
ctx.paint()

ctx.set_source_rgb(0, 1, 0)
ctx.set_line_width(3)
ctx.arc(200, 200, 35, 0, 2 * math.pi)
ctx.stroke()

surface.write_to_png("circulo.png")