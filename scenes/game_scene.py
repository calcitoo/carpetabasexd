if __name__ == "__main__": # Solo para que no ejecutes este archivo
    import sys
    print(
        "\033[38;2;255;0;0mESTE MODULO NO DEBE EJECUTARSE. EJECUTAR main.py\033[0m\n"
        * 3
    )
    sys.exit()

import pygame

from pygame.locals import (K_ESCAPE, KEYDOWN, QUIT, )

from elements.player import Player

from elements.enemy import Enemy

from scenes import gameover

""""
Este es el modulo game_scene, aqui se encuentra 
la escena en donde ocurre nuestro juego
"""
crosshair_rect = None



def gameloop(screen):
    ''' 1.- Definimos el fondo de nuestra escena'''
    background_image = pygame.image.load("assets/pixelBackground.jpg").convert()
    crosshair_image = pygame.image.load("assets/crosshair.png").convert()
    crosshair_image.set_colorkey((255,255,255))
    crosshair_image = pygame.transform.scale(crosshair_image, (70, 70))
    crosshair_rect = crosshair_image.get_rect()
    
    ''' 2.- generador de enemigos'''
    ADDENEMY = pygame.USEREVENT + 1
    pygame.time.set_timer(ADDENEMY, 600)

    ''' 3.- creamos la instancia de jugador'''
    player = Player(screen)

    ''' 4.- contenedores de enemigos y jugador'''
    enemies = pygame.sprite.Group()
    all_sprites = pygame.sprite.Group()
    all_sprites.add(player)

    clock = pygame.time.Clock()

    # variable booleana para manejar el loop
    running = True

    #destructor de cursor
    pygame.mouse.set_visible(False)
    

    # loop principal del juego
    while running:
        screen.blit(background_image, [0, 0])
        crosshair_rect.center = pygame.mouse.get_pos()
        screen.blit(crosshair_image, crosshair_rect)



        # iteramos sobre cada evento en la cola
        for event in pygame.event.get():
            # se presiono una tecla?
            if event.type == KEYDOWN:
                # era la tecla de escape? -> entonces terminamos
                if event.key == K_ESCAPE:
                    running = False

            # fue un click al cierre de la ventana? -> entonces terminamos
            elif event.type == QUIT:
                running = False

            # es un evento que agrega enemigos?
            elif event.type == ADDENEMY:
                new_enemy = Enemy(screen)
                enemies.add(new_enemy)
                all_sprites.add(new_enemy)

            # POR HACER (2.4): Detectar click y disparar
            elif event.type == pygame.MOUSEBUTTONDOWN:
                player.shoot(pygame.mouse.get_pos())
        # dibujamos todos los sprites
        for entity in all_sprites:
            screen.blit(entity.surf, entity.rect)

        # POR HACER (2.5): Pintar balas en pantalla
        for bullet in player.projectiles:
            screen.blit(bullet.surf, bullet.rect)
        # POR HACER (2.5): Destruir balas y bugs si chocan
        pygame.sprite.groupcollide(player.projectiles,enemies,True,True)
        # vemos si algun enemigo a chocado con el jugador
        if pygame.sprite.spritecollideany(player, enemies):
            # si pasa, removemos al jugador y detenemos el loop del juego
            player.kill()
            pygame.mouse.set_visible(True)
            result = gameover.gameloop(screen)
            if result == "retry":
                return gameloop(screen)
            else:
                return     
        
        # obtenemos todas las teclas presionadas actualmente
        pressed_keys = pygame.key.get_pressed()
        # actualizamos el sprite del jugador basado en las teclas presionadas
        player.update(pressed_keys)
        # actualizamos los enemigos
        enemies.update()
    
    
    
    
        # actualizamos la interfaz
    
    
        pygame.display.flip()
    

        clock.tick(30)