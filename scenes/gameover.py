import pygame   
from pygame.locals import QUIT

def gameloop(screen):
    gameover_image = pygame.image.load("assets/gameover.png").convert()
    gameover_image = pygame.transform.scale(gameover_image, (screen.get_width(), screen.get_height()))
    pygame.mouse.set_visible(True)
    clock = pygame.time.Clock()
    yes_rect = pygame.Rect(0, 0, 180, 90)
    yes_rect.center = (450, 506)
    no_rect = pygame.Rect(0, 0, 180, 90)
    no_rect.center = (550, 505)

    while True:
        screen.blit(gameover_image, (0, 0))
        mouse_pos = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == QUIT:
                return "exit"
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if yes_rect.collidepoint(mouse_pos):
                    return "retry"
                if no_rect.collidepoint(mouse_pos):
                    return "exit"

        pygame.display.flip()
        clock.tick(60)