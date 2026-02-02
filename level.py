# level.py

import pygame
from settings import TILE_SIZE, LEVELS, TILESET_IMG, SKY
from sprites import Player, Platform

class Level:
    def __init__(self, screen, level_index=0, troll_mode=True):
        self.screen = screen
        self.level_index = level_index
        self.troll_mode = troll_mode

        self.all_sprites = pygame.sprite.Group()
        self.platforms = pygame.sprite.Group()

        self.camera_offset = pygame.math.Vector2(0, 0)

        self.tileset = pygame.image.load(TILESET_IMG).convert_alpha()
        self.tile_block = pygame.transform.scale(self.tileset, (TILE_SIZE, TILE_SIZE))

        self.player = None
        self.load_level(LEVELS[self.level_index])

        self.font = pygame.font.SysFont(None, 24)

    def load_level(self, data):
        for row_index, row in enumerate(data):
            for col_index, char in enumerate(row):
                x = col_index * TILE_SIZE
                y = row_index * TILE_SIZE

                if char == "#":
                    Platform((x, y), self.tile_block, self.all_sprites, self.platforms)
                if char == ".":
                    continue

        # Player start – trochu troll: spawn lehce nad zemí
        self.player = Player((TILE_SIZE * 2, TILE_SIZE * 2), self.all_sprites, self.platforms, troll_mode=self.troll_mode)

    def update(self, dt):
        self.all_sprites.update(dt)

        # Kamera sleduje hráče
        self.camera_offset.x = -self.player.rect.centerx + self.screen.get_width() // 2
        self.camera_offset.y = -self.player.rect.centery + self.screen.get_height() // 2

    def draw(self):
        self.screen.fill(SKY)

        for sprite in self.all_sprites:
            offset_rect = sprite.rect.move(self.camera_offset)
            self.screen.blit(sprite.image, offset_rect)

        # Troll text
        text = self.font.render("Tip: Ovládání se občas rozhodne žít vlastním životem.", True, (0, 0, 0))
        self.screen.blit(text, (20, 20))

    def is_player_dead(self):
        # Spadl moc dolů
        return self.player.rect.top > 2000

    def is_level_finished(self):
        # Troll: konec levelu je prostě hodně vpravo
        return self.player.rect.centerx > TILE_SIZE * (len(LEVELS[self.level_index][0]) - 2)
