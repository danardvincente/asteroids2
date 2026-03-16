import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_ROTATE_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS
from shot import Shot



class Player(CircleShape):

    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0

    
    # self.position is an instance variable in the parent class (CircleShape)
    """ A player will look like a triangle, even though we'll use a circle to represent its hitbox. """
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]


    def draw(self, screen):

        pygame.draw.polygon(screen, "white", self.triangle(), width= LINE_WIDTH)


    def rotate(self, the_dt):
        
        self.rotation += PLAYER_ROTATE_SPEED * the_dt


    def update(self, dt):
        
        self.shot_cooldown -= dt # rate-limited to one shot every 0.3 secs

        keys = pygame.key.get_pressed()
        # pressing the 'a' and 'd' keys rotates the player left and right each frame
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            if self.shot_cooldown > 0:
                return
            else:
                self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
                self.shoot()



    def move(self, dt):
        """ It will modify the player's position using the following math: """
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    
    def shoot(self):
        """ pygame.Vector2(0, 1) - a unit vector pointing "down" (pygame's forward direction).
            .rotate(self.rotation) — rotates that vector to match the player's current facing direction.
            * PLAYER_SHOOT_SPEED — scales it up to 500 units per second, giving the shot its speed.
        """
        ply_shots = Shot(self.position.x, self.position.y)
        ply_shots.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
        







