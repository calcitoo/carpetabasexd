if __name__ == "__main__": # Solo para que no ejecutes este archivo
    import sys
    print(
        "\033[38;2;255;0;0mESTE MODULO NO DEBE EJECUTARSE. EJECUTAR main.py\033[0m\n"
        * 3
    )
    sys.exit()

import pygame

class Bullet(pygame.sprite.Sprite):
    def __init__(self,pos,direction,screen_width,screen_height):
        super(Bullet, self).__init__()
        # POR HACER (2.1): Variables requeridas por nuestra bala
        self.surf = pygame.Surface((10,10))
        self.surf.fill((255,255,255))
        self.rect = self.surf.get_rect(center = pos)

        self.speed = 20
        self.direction = direction 
        self.screen_width = screen_width
        self.screen_height = screen_height

    def update(self):
        # POR HACER (2.2): Mover la bala y destruirla si se sale de la pantalla
        self.rect.move_ip(self.direction[0]*self.speed, self.direction[1]* self.speed)
        if (self.rect.left < 0 
                or self.rect.right > self.screen_width 
                or self.rect.bottom < 0 
                or self.rect.top > self.screen_height):
            self.kill()