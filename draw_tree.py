import pygame
import math

pygame.init()
info = pygame.display.Info()
w,h = info.current_w, info.current_h
screen = pygame.display.set_mode((w,h), pygame.FULLSCREEN)
clock = pygame.time.Clock()

def draw_tree(x,y,angle,depth,length, color_hue,spread_angle):
    if depth == 0:
        return
    
    x2 = x + math.cos(angle)* length
    y2 = y - math.sin(angle)* length
    color = pygame.Color(0)
    color.hsva = (color_hue % 360,100,100,100)
    pygame.draw.line(screen,color,(x,y),(x2,y2),max(1,depth))

    new_len = length * 0.75

    draw_tree(x2,y2,angle-spread_angle,depth-1,new_len,color_hue + 15,spread_angle)
    draw_tree(x2,y2,angle+spread_angle,depth-1,new_len,color_hue + 15,spread_angle)

running = True
while running:
    screen.fill((0, 0, 0))
    mx, my = pygame.mouse.get_pos()
    mouse_angle = (mx / w) * math.pi
    start_hue = (my / h) * 360
    start_len = (h / 4.5) *(my / h + 0.5)
    draw_tree(w // 2, h-50,math.pi / 2,10,start_len, start_hue,mouse_angle)

    for event in pygame.event.get():
        if event.type == pygame.QUIT or(event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
            running = False
        
        pygame.display.flip()
        clock.tick(60)

pygame.quit()