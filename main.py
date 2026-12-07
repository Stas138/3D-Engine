from objects import *
import pygame

W,H=800,600
sc=pygame.display.set_mode((W,H))
clock=pygame.time.Clock()

cx,cy,cz=0,5,0
cspeed=0.1
rz=0
rx=0

a=0

Sun=dirLight((0,-1,0))

pygame.event.set_grab(True)
pygame.mouse.set_visible(False)
while True:
    sc.fill((0,0,0))
    depth_buffer = [[float('inf')] * W for _ in range(H)]
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            quit()

    a+=0.5
    cube.set_rotation(0,0,a)
    mx,my=pygame.mouse.get_rel()
    rz+=mx*0.3
    rx+=my*0.3
    camera.set_rotation(rx,0,rz)
    pygame.mouse.set_pos(W//2,H//2)

    keys=pygame.key.get_pressed()
    if keys[pygame.K_w]:
        cy-=cspeed
    if keys[pygame.K_s]:
        cy+=cspeed
    if keys[pygame.K_d]:
        cx+=cspeed
    if keys[pygame.K_a]:
        cx-=cspeed

    camera.set_position(cx,cy,cz)

    camera.update([cube],W,H)
    camera.basic_shader([cube],Sun)

    for fig in camera.screen_points:
        for i,pol in enumerate(camera.clipped_polygons[fig]):
            visible = camera.backface_culling([cube])
            source = camera.clipped_polygon_sources[fig][i]
            if source not in visible[fig]:
                continue
            p1, p2, p3 = pol
            p1, p2, p3 = (
                camera.screen_points[fig][p1],
                camera.screen_points[fig][p2],
                camera.screen_points[fig][p3]
            )
            if fig.poligons_shades:
                source = camera.clipped_polygon_sources[fig][i]
                red = int(fig.poligons_shades[source] * 255)
            else:
                red=255
            draw_triangle_zbuffer(sc, depth_buffer, p1, p2, p3, (red, 0, 0), W, H)

    print(clock.get_fps())
    clock.tick(1000)
    pygame.display.update()