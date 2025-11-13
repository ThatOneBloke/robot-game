import pgzrun
import random
from pgzero.keyboard import keys

run = True
score = 0
robotlife = 3
WIDTH = 500
HEIGHT = 500

bombX = (random.randint(20, 480))
bombY = (random.randint(20, 480))
coinX = (random.randint(20, 480))
coinY = (random.randint(20, 480))

bg = Actor("bg.png", (250, 250))
bomb = Actor("bomb.png", (bombX, bombY))
coin = Actor("coin.png", (coinX, coinY))
robot = Actor("robotstand.png", (250, 250))


def draw():
    global run, robotlife, score
    screen.clear()
    bg.draw()
    robot.draw()
    bomb.draw()
    coin.draw()
    screen.draw.text("health = " + str(robotlife), (20, 20))
    screen.draw.text("score = " + str(score), (20, 40))
    if run == False:
        screen.fill("red")
        screen.draw.text("game over",  (250, 250))
    

def update():
    global run, robotlife, score
    if keyboard.left:
        robot.image = "robotleft.png"
        robot.x -= 5
    elif keyboard.right:
        robot.image = "robotright.png"
        robot.x += 5
    elif keyboard.up:
        robot.image = "robotstand.png"
        robot.y -= 5
    elif keyboard.down:
        robot.image = "robotstand.png"
        robot.y += 5
    else:
        robot.image = "robotstand.png"
    if robot.colliderect(coin):
        score += 1
        coin.x = random.randint(20, 480)
        coin.y = random.randint(20, 480)
    if robot.colliderect(bomb):
        robotlife -= 1
        bomb.x = random.randint(20, 480)
        bomb.y = random.randint(20, 480)
    if robotlife == 0:
        run = False

pgzrun.go()