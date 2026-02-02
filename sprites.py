# sprites.py

import pygame
from settings import TILE_SIZE, PLAYER_IMG, GRAVITY, JUMP_FORCE, TROLL_ICE_FRICTION, MAX_X_SPEED

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, all_sprites, platforms, troll_mode=True):
        super().__init__(all_sprites)
        self.image = pygame.image.load(PLAYER_IMG).convert_alpha()
        self.image = pygame.transform.scale(self.image, (TILE_SIZE, int(TILE_SIZE * 1.2)))
        self.rect = self.image.get_rect(topleft=pos)

        self.vel = pygame.math.Vector2(0, 0)
        self.on_ground = False
        self.platforms = platforms
        self.troll_mode = troll_mode
        self.troll_flip_controls = False  # občas otočí ovládání

        self.troll_timer = 0

    def handle_input(self):
        keys = pygame.key.get_pressed()
        direction = 0

        # Troll: někdy otočíme ovládání
        if self.troll_mode and self.troll_flip_controls:
            left_key, right_key = pygame.K_d, pygame.K_a
        else:
            left_key, right_key = pygame.K_a, pygame.K_d

        if keys[left_key]:
            direction -= 1
        if keys[right_key]:
            direction += 1

        # Troll: lehce klouzavý pohyb
        self.vel.x += direction * 1.2
        if self.vel.x > MAX_X_SPEED:
            self.vel.x = MAX_X_SPEED
        if self.vel.x < -MAX_X_SPEED:
            self.vel.x = -MAX_X_SPEED

        if keys[pygame.K_SPACE] and self.on_ground:
            self.vel.y = JUMP_FORCE
            self.on_ground = False

    def apply_physics(self):
        self.vel.y += GRAVITY
        # Troll: pseudo-friction
        if self.on_ground:
            if self.vel.x > 0:
                self.vel.x -= TROLL_ICE_FRICTION
                if self.vel.x < 0:
                    self.vel.x = 0
            elif self.vel.x < 0:
                self.vel.x += TROLL_ICE_FRICTION
                if self.vel.x > 0:
                    self.vel.x = 0

    def collide(self, dx, dy):
        self.on_ground = False
        for platform in self.platforms:
            if self.rect.colliderect(platform.rect):
                if dx > 0:
                    self.rect.right = platform.rect.left
                    self.vel.x = 0
                if dx < 0:
                    self.rect.left = platform.rect.right
                    self.vel.x = 0
                if dy > 0:
                    self.rect.bottom = platform.rect.top
                    self.vel.y = 0
                    self.on_ground = True
                if dy < 0:
                    self.rect.top = platform.rect.bottom
                    self.vel.y = 0

    def update(self, dt):
        self.handle_input()
        self.apply_physics()

        # Troll: občas random přepne flip controls
        self.troll_timer += dt
        if self.troll_mode and self.troll_timer > 3000:  # každé ~3s
            self.troll_flip_controls = not self.troll_flip_controls
            self.troll_timer = 0

        # Pohyb po ose X
        dx = self.vel.x
        self.rect.x += dx
        self.collide(dx, 0)

        # Pohyb po ose Y
        dy = self.vel.y
        self.rect.y += dy
        self.collide(0, dy)


class Platform(pygame.sprite.Sprite):
    def __init__(self, pos, image, all_sprites, platforms):
        super().__init__(all_sprites, platforms)
        self.image = image
        self.rect = self.image.get_rect(topleft=pos)
