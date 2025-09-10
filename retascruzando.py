import cairo 


WIDTH, HEIGHT = 800, 800 
surface = cairo.ImageSurface(cairo.FORMAT_RGB24, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

ctx.set_source_rgb(1,1,1)
ctx.paint()

ctx.set_source_rgb(0,0,0)
ctx.set_line_width(8)
ctx.move_to(100, 100)    
ctx.line_to(700, 700) 
ctx.stroke()

ctx.set_source_rgb(1,0,0)
ctx.set_line_width(6)
ctx.move_to(100, 700)
ctx.line_to(700, 100)
ctx.stroke()    

surface.write_to_png("retascruzando.png")   