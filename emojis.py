import cairo
import math


WIDTH, HEIGHT = 400, 400
surface = cairo.ImageSurface(cairo.FORMAT_RGB24, WIDTH, HEIGHT)
ctx = cairo.Context(surface)
ctx.set_source_rgb(1, 1, 1)
ctx.paint()


# emoji feliz 
ctx.set_source_rgb(1, 1, 0)
ctx.arc(150, 200, 35, 0, 2 * math.pi)
ctx.fill()

# olhos
ctx.set_source_rgb(0, 0, 0)
ctx.arc(142, 188, 3, 0, 2 * math.pi)
ctx.fill()

ctx.arc(158, 188, 3, 0, 2 * math.pi)
ctx.fill()

# boca
ctx.arc(150, 207, 15, 0, math.pi)
ctx.set_line_width(3)
ctx.stroke()


#emoji triste 


ctx.set_source_rgb(1, 1, 0) #rosto amarelo
ctx.arc(250, 200, 35, 0, 2 * math.pi)
ctx.fill()

# olho esquerdo
ctx.set_source_rgb(0, 0, 0)
ctx.arc(242, 188, 3, 0, 2 * math.pi)
ctx.fill()

# olho direito
ctx.arc(258, 188, 3, 0, 2 * math.pi)
ctx.fill()

# boca
ctx.arc(250, 217, 15, math.pi, 2 * math.pi) #boca triste
ctx.set_line_width(2)
ctx.stroke()

surface.write_to_png("emojis_feliz_triste.png")