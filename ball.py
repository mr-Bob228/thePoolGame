from pygame import *
from settings import *

class Ball():
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.radius = 15
        self.speed_x =0
        self.speed_y = 0

    def draw(self, screen):
        draw.circle(screen, self.color,(self.x, self.y), self.radius)

    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y

