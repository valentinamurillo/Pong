import pygame
# VALENTINA MURILLO MUÑOZ
# 2025-2

pygame.init()

black = (0, 0, 0)
white = (255, 255, 255)
gray = (200, 200, 200)
pink = (255, 100, 180)
screen_size = (800, 600)

#variables jugadores/pelota
player1_y = 250
player2_y = 250
player1_speed = 0
player2_speed = 0
ball_x = 400
ball_y = 300
ball_x_speed = 5
ball_y_speed = 5

#variables de puntaje
player1_score = 0
player2_score = 0

#fuentes
game_font = pygame.font.Font("PressStart2P.ttf", 72)
medium_font = pygame.font.Font("PressStart2P.ttf", 48)
small_font = pygame.font.Font("PressStart2P.ttf", 16)

screen = pygame.display.set_mode(screen_size)
clock = pygame.time.Clock()
pygame.display.set_caption("Pong")

game_over = False

while not game_over:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        
        if event.type == pygame.KEYDOWN:
            #movimiento jugador 1
            if event.key == pygame.K_w:
                player1_speed = -6
            if event.key == pygame.K_s:
                player1_speed = 6
            #movimiento jugador 2
            if event.key == pygame.K_UP:
                player2_speed = -6
            if event.key == pygame.K_DOWN:
                player2_speed = 6

        if event.type == pygame.KEYUP:
            #detener jugador 1
            if event.key == pygame.K_w or event.key == pygame.K_s:
                player1_speed = 0
            #detener jugador 2
            if event.key == pygame.K_UP or event.key == pygame.K_DOWN:
                player2_speed = 0
    
    #revisa si la pelota colisiona con los bordes superior o inferior
    if ball_y <= 10 or ball_y >= 590:
        ball_y_speed *= -1 #invierte la direccion

    #revisa si la pelota colisiona con los bordes izquierdo o derecho
    if ball_x <= 0: 
        ball_x = 400
        ball_y = 300
        ball_x_speed *= -1
        player2_score += 1 #suma punto al jugador 2

    if ball_x >= 800:
        ball_x = 400
        ball_y = 300
        ball_x_speed *= -1
        player1_score += 1 #suma punto al jugador 1

    #revisa si la pelota colisiona con los jugadores
    if (ball_x <= 20 and player1_y < ball_y < player1_y + 100) or (ball_x >= 770 and player2_y < ball_y < player2_y + 100):
        ball_x_speed *= -1
    

    #movimiento de los jugadores/pelota
    player1_y += player1_speed
    player2_y += player2_speed
    ball_x += ball_x_speed
    ball_y += ball_y_speed

    #limites de movimiento jugadores arriba/abajo
    if player1_y > 510:
        player1_y = 510

    if player1_y < 0:
        player1_y = 0

    if player2_y > 510:
        player2_y = 510

    if player2_y < 0:
        player2_y = 0

    screen.fill(black)

    pygame.draw.rect(screen, white, [10, player1_y, 10, 100])  # jugador 1
    pygame.draw.rect(screen, white, [780, player2_y, 10, 100]) # jugador 2
    pygame.draw.rect(screen, white, [ball_x, ball_y, 15, 15]) # pelota
    pygame.draw.aaline(screen, gray, [400, 0], [400, 600], 5)

    #mostrar puntajes
    player1_score_text = medium_font.render(str(player1_score), True, gray)
    screen.blit(player1_score_text, (200, 10))
    screen.blit(small_font.render("PLAYER 1", True, gray), (175, 60))

    player2_score_text = medium_font.render(str(player2_score), True, gray)
    screen.blit(player2_score_text, (600, 10))
    screen.blit(small_font.render("PLAYER 2", True, gray), (575, 60))

    #ganador al llegar a 10 puntos
    if player1_score == 10 or player2_score == 10:
        winner = "PLAYER 1" if player1_score == 10 else "PLAYER 2"
        line1 = game_font.render("WINNER", True, pink)
        line2 = game_font.render(winner, True, pink)
        rect1 = line1.get_rect(center=(400, 230))
        rect2 = line2.get_rect(center=(400, 320))
        pygame.draw.rect(screen, black, [0, 150, 800, 300])
        screen.blit(line1, rect1)
        screen.blit(line2, rect2)

        #reiniciar el juego o salir
        line3 = small_font.render("Press R to Restart or Q to Quit", True, gray)
        rect3 = line3.get_rect(center=(400, 400))
        screen.blit(line3, rect3)
        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    waiting = False
                    game_over = True

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:  #reiniciar con tecla r
                        player1_y = 250
                        player2_y = 250
                        player1_speed = 0
                        player2_speed = 0
                        ball_x = 400
                        ball_y = 300
                        ball_x_speed = 5
                        ball_y_speed = 5
                        player1_score = 0
                        player2_score = 0
                        waiting = False

                    if event.key == pygame.K_q:  #salir con tecla q
                        waiting = False
                        game_over = True

    pygame.display.flip()
    clock.tick(60)

pygame.quit()