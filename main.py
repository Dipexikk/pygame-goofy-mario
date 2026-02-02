# main.py

import pygame
from settings import WIDTH, HEIGHT, FPS, TITLE
from menu import Menu
from level import Level

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    running = True
    state = "MENU"
    level = None

    while running:
        dt = clock.tick(FPS)
        events = pygame.event.get()

        for event in events:
            if event.type == pygame.QUIT:
                running = False

        if state == "MENU":
            menu = Menu(screen)
            # jednoduchý menu loop
            while state == "MENU" and running:
                dt = clock.tick(FPS)
                events = pygame.event.get()
                for event in events:
                    if event.type == pygame.QUIT:
                        running = False
                        break

                choice = menu.update(events)
                if choice is not None:
                    if choice == 0:  # Start troll
                        level = Level(screen, level_index=0, troll_mode=True)
                        state = "GAME"
                        break
                    elif choice == 1:  # „Normální“ – stejně troll
                        level = Level(screen, level_index=0, troll_mode=False)
                        state = "GAME"
                        break
                    elif choice == 2:
                        running = False
                        break

                menu.draw()
                pygame.display.flip()

        elif state == "GAME":
            level.update(dt)
            level.draw()

            if level.is_player_dead():
                # jednoduchý respawn
                level = Level(screen, level_index=0, troll_mode=level.troll_mode)

            if level.is_level_finished():
                # Troll „výhra“
                font = pygame.font.SysFont(None, 64)
                text = font.render("Gratuluju, nic se nestalo.", True, (0, 0, 0))
                screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2))
                pygame.display.flip()
                pygame.time.wait(3000)
                state = "MENU"

            pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
