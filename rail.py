import pygame
import csv

class node:
    def __init__(self, x, y):
        self.p = pygame.Vector2(x, y)
        self.r = 8
        self.c = "red"
        self.pressed = False
    def highlight(self, vdu:pygame.display):
        pygame.draw.rect(vdu, pygame.Color(255, 255, 255), pygame.Rect(self.p.x-13, self.p.y-13, 26, 26), width=4)

class track:
    def __init__(self, ident:str, start:node, end:node, length:int):
        self.ident = ident
        self.start = start
        self.end = end
        self.length = length
        self.c = pygame.Color(125, 125, 125)
        self.isrouted = False
        self.occupied = False
    def draw(self, vdu:pygame.display):
        pygame.draw.line(vdu, self.c, self.start.p, self.end.p, 4)

alltracks = []
with open('track_layout.csv') as layout:
    scenery_object = csv.reader(layout)
    for railobj in scenery_object:
        if railobj[0] == 'tc_name': pass
        else:
            evaltrack = track(
                ident=railobj[0],
                start=node(
                    int(railobj[1]),
                    int(railobj[2])
                ),
                end=node(
                    int(railobj[3]),
                    int(railobj[4])
                ),
                length=int(railobj[5])
            )
            alltracks.append(evaltrack)

pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill("black")

    for i in range(len(alltracks)):
        k = alltracks[i]
        k.draw(screen)

    pygame.display.flip()

    dt = clock.tick(60)/1000