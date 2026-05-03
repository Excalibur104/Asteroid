from circleshape import CircleShape
from constants import LINE_WIDTH, SHOT_RADIUS
import pygame


class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, SHOT_RADIUS)
        self.velocity = pygame.Vector2(0, 0)

    def draw(self, screen):
        pygame.draw.circle(screen, "red", self.position, self.radius, LINE_WIDTH) #LINE_WIDTH makes it a holo circle
    
    def update(self, dt):
        self.position += self.velocity * dt