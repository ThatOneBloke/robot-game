import pygame
import random
pygame.init()
screen = pygame.display.set_mode((500, 500))
bg = pygame.image.load("robot game/images/bg.png")
player = pygame.image.load("robot game/images/robot stand.png")
coin = pygame.image.load("robot game/images/coin.png")
bomb = pygame.image.load("robot game/images/bomb.png")
coinX = random.randint(20, 480)
coinY = random.randint(20, 280)
bombX = random.randint(20, 480)
bombY = random.randint(20, 280)

pygame.display.update()

run = True
while run:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            run = False
            keypressed = pygame.key.get_pressed()
            if keypressed[pygame.K_LEFT]:
                squarex -= 30
            elif keypressed[pygame.K_UP]:
                squarey -= 30
            elif keypressed[pygame.K_RIGHT]:
                squarex += 30
            elif keypressed[pygame.K_DOWN]:
                squarey += 30
    screen.blit(bg, (0, 0))
    screen.blit(player, (250, 250))
    screen.blit(coin, (coinX, coinY))
    screen.blit(bomb, (bombX, bombY))
    pygame.display.update()