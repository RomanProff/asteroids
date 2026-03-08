import pygame
from constants import *
from circleshape import CircleShape

class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, 0)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, SHOT_RADIUS, LINE_WIDTH)

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        self.position += self.velocity * dt

    def update(self, dt):
        self.move(dt)