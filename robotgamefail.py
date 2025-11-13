import pygame
import pgzrun
import random
pygame.init()
playerx = 250
playery = 250
screen = pygame.display.set_mode((500, 500))
bg = pygame.image.load("robot game/images/bg.png")
player = pygame.image.load("robot game/images/robot stand.png")
coin = pygame.image.load("robot game/images/coin.png")
bomb = ("bomb.png", ())
coinX = random.randint(20, 480)
coinY = random.randint(20, 280)
bombX = random.randint(20, 480)
bombY = random.randint(20, 280)
bomb = Actor("bomb.png", (bombX, bombY))
pygame.display.update()

def update():
    global run
    if keyboard.left:
        player.x -= 5
    elif keyboard.right:
        player.x += 5
    elif keyboard.up:
        player.y -= 5
    elif keyboard.down:
        player.y += 5

run = True
while run:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            run = False
    screen.blit(player, (playerx, playery))
    screen.blit(coin, (coinX, coinY))
    pygame.display.update()