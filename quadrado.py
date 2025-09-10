import cairo

# criando a superfície de desenho
WIDTH, HEIGHT = 400, 400    
surface = cairo.ImageSurface(cairo.FORMAT_RGB24, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

# fundo branco
ctx.set_source_rgb(1, 1, 1)
ctx.paint() 

# quadrado preto
ctx.set_source_rgb(0, 0, 0)
# definindo a largura da linha
ctx.set_line_width(8)
# desenhando o quadrado
ctx.rectangle(100, 100, 200, 200)
# aplicando o traço/RASTEIRIZAÇÃO
ctx.stroke()

surface.write_to_png("quadrado.png")
