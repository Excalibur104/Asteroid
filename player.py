import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, SHOT_RADIUS, PLAYER_SHOOT_COOLDOWN_SECONDS
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cd = 0 
    
        # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1) #starting vector
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector


    def update(self, dt):
        keys = pygame.key.get_pressed()

        if self.shot_cd > 0: # if CD is Greater tham 0 sub by dt
            self.shot_cd -= dt

        if keys[pygame.K_a]:
            self.rotate(-dt)#this triggers the math in rotate() with a negative value

        if keys[pygame.K_d]:
            self.rotate(dt)#this triggers the math in rotate() with a positive value
        
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            if self.shot_cd <= 0: #if CD is less (LT or Eq)<= 0 shoot
                self.shoot()
                self.shot_cd = PLAYER_SHOOT_COOLDOWN_SECONDS 
                

    def shoot(self):
        shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)#create projectile at x, y with
        
        derction = pygame.Vector2(0, 1).rotate(self.rotation)
        shot.velocity = derction * PLAYER_SHOOT_SPEED