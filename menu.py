# menu.py

import pygame
from settings import WIDTH, HEIGHT, WHITE, BLACK

class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.font_big = pygame.font.SysFont(None, 72)
        self.font_small = pygame.font.SysFont(None, 32)
        self.selected = 0
        self.options = ["Start (troll)", "Normální (lol ne)", "Quit"]

    def update(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.selected = (self.selected - 1) % len(self.options)
                if event.key == pygame.K_DOWN:
                    self.selected = (self.selected + 1) % len(self.options)
                if event.key == pygame.K_RETURN:
                    return self.selected
        return None

    def draw(self):
        self.screen.fill(BLACK)
        title = self.font_big.render("Troll Mario", True, WHITE)
        self.screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 80))

        for i, option in enumerate(self.options):
            color = WHITE if i == self.selected else (150, 150, 150)
            text = self.font_small.render(option, True, color)
            self.screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 220 + i * 40))

        troll_text = self.font_small.render("Varování: fyzika není psychicky stabilní.", True, WHITE)
        self.screen.blit(troll_text, (WIDTH // 2 - troll_text.get_width() // 2, HEIGHT - 80))
